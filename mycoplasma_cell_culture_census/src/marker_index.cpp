// Exact canonical 31-mer indexing and read scoring for the frozen assay.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <functional>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <zlib.h>

using Key = uint64_t;
constexpr unsigned k = 31;
constexpr Key mask = (Key{1} << (2 * k)) - 1;
constexpr size_t filter_bits = size_t{1} << 28;

struct Hash {
    size_t operator()(Key key) const {
        key ^= key >> 30;
        key *= 0xbf58476d1ce4e5b9ULL;
        key ^= key >> 27;
        key *= 0x94d049bb133111ebULL;
        return key ^ (key >> 31);
    }
};

class Filter {
    std::vector<uint64_t> words = std::vector<uint64_t>(filter_bits / 64);
public:
    void add(Key key) {
        auto bit = Hash{}(key) & (filter_bits - 1);
        words[bit / 64] |= uint64_t{1} << (bit % 64);
    }
    bool contains(Key key) const {
        auto bit = Hash{}(key) & (filter_bits - 1);
        return words[bit / 64] & (uint64_t{1} << (bit % 64));
    }
};

template<class Use>
void windows(std::string_view sequence, Use use) {
    Key forward = 0, reverse = 0;
    unsigned valid = 0;
    constexpr auto code = [] {
        std::array<int, 256> result{};
        result.fill(-1);
        result['A'] = result['a'] = 0;
        result['C'] = result['c'] = 1;
        result['G'] = result['g'] = 2;
        result['T'] = result['t'] = 3;
        return result;
    }();
    for (size_t i = 0; i < sequence.size(); ++i) {
        auto base = code[static_cast<unsigned char>(sequence[i])];
        if (base < 0) {
            valid = 0;
            continue;
        }
        forward = ((forward << 2) | base) & mask;
        reverse = (reverse >> 2) | (Key(3 - base) << (2 * (k - 1)));
        if (valid < k) ++valid;
        if (valid == k) use(std::min(forward, reverse), i + 1 - k);
    }
}

bool complex(Key key) {
    unsigned seen = 0, length = 0, previous = 4;
    for (unsigned i = 0; i < k; ++i, key >>= 2) {
        unsigned base = key & 3;
        seen |= 1u << base;
        length = base == previous ? length + 1 : 1;
        if (length == 8) return false;
        previous = base;
    }
    return std::popcount(seen) >= 3;
}

template<class Use>
void fasta(const std::string &path, Use use) {
    gzFile file = gzopen(path.c_str(), "rb");
    if (!file) throw std::runtime_error("Cannot open " + path);
    gzbuffer(file, 1 << 20);
    std::array<char, 1 << 16> line{};
    std::string name, sequence;
    bool starts_line = true;
    while (gzgets(file, line.data(), line.size())) {
        std::string_view part(line.data());
        bool complete_line = part.ends_with('\n');
        if (complete_line) part.remove_suffix(1);
        if (part.ends_with('\r')) part.remove_suffix(1);
        if (starts_line && part.starts_with('>')) {
            if (!name.empty()) use(name, sequence);
            name = part.substr(1, part.find_first_of(" \t") - 1);
            sequence.clear();
            if (!complete_line) throw std::runtime_error("Oversize FASTA header");
        } else {
            if (name.empty()) throw std::runtime_error("FASTA missing header");
            sequence.append(part);
        }
        starts_line = complete_line;
    }
    if (!gzeof(file) || gzclose(file) != Z_OK || name.empty())
        throw std::runtime_error("Invalid or truncated FASTA " + path);
    use(name, sequence);
}

// Store taxon, evidence type and locus compactly for exact lookups.
uint32_t marker(unsigned taxon, unsigned type, unsigned locus) {
    if (taxon >= 11 || type >= 4 || locus >= (1u << 24))
        throw std::runtime_error("Invalid marker fields");
    return ((taxon + 1) << 26) | (type << 24) | locus;
}
unsigned taxon_of(uint32_t code) { return (code >> 26) - 1; }
unsigned type_of(uint32_t code) { return (code >> 24) & 3; }
unsigned locus_of(uint32_t code) { return code & ((1 << 24) - 1); }

struct Interval {
    size_t start, end;
    unsigned type, locus;
};
struct Genome {
    int taxon;
    std::string fasta_path;
    std::unordered_map<std::string, std::vector<Interval>> intervals;
    std::unordered_set<std::string> circular;
};

using Markers = std::unordered_map<Key, uint32_t, Hash>;
void build(const std::string &input, const std::string &output) {
    std::ifstream manifest(input);
    std::vector<Genome> genomes;
    int taxon;
    std::string path, annotation;
    while (manifest >> taxon >> path >> annotation) {
        Genome genome{taxon, path, {}, {}};
        if (annotation != "-") {
            std::ifstream regions(annotation);
            std::string name;
            Interval interval{};
            while (regions >> name >> interval.start >> interval.end >> interval.type >> interval.locus) {
                if (interval.end <= interval.start) throw std::runtime_error("Empty interval");
                if (interval.type == 4) genome.circular.insert(name);
                else genome.intervals[name].push_back(interval);
            }
            if (!regions.eof() || genome.intervals.empty()) throw std::runtime_error("Invalid marker regions");
        }
        genomes.push_back(std::move(genome));
    }
    if (!manifest.eof() || genomes.size() != 14) throw std::runtime_error("Invalid genome inventory");
    Markers index;
    index.reserve(8000000);
    for (auto &genome : genomes) {
        if (genome.taxon < 0) continue;
        fasta(genome.fasta_path, [&](const auto &name, const auto &sequence) {
            auto found = genome.intervals.find(name);
            if (found == genome.intervals.end()) return;
            auto extended = genome.circular.contains(name) ? sequence + sequence.substr(0, k - 1) : std::string{};
            std::string_view bases = extended.empty() ? std::string_view(sequence) : std::string_view(extended);
            for (const auto &span : found->second) {
                if (span.end > bases.size()) throw std::runtime_error("Interval exceeds sequence " + name + ": " + std::to_string(span.end) + " / " + std::to_string(bases.size()) + "");
                windows(bases.substr(span.start, span.end - span.start),
                        [&](Key key, size_t offset) {
                    auto locus = span.locus;
                    if (genome.taxon < 8) locus += (span.start + offset) / 1000;
                    auto code = marker(genome.taxon, span.type, locus);
                    auto [entry, inserted] = index.try_emplace(key, code);
                    if (!inserted && entry->second != code) entry->second = 0;
                });
            }
            genome.intervals.erase(found);
        });
        if (!genome.intervals.empty()) throw std::runtime_error("Annotation sequence not in FASTA");
        std::cerr << "Collected candidates for panel " << genome.taxon << '\n';
    }
    Filter filter;
    for (auto it = index.begin(); it != index.end();) {
        if (!it->second || !complex(it->first)) it = index.erase(it);
        else {
            filter.add(it->first);
            ++it;
        }
    }
    for (const auto &genome : genomes) {
        unsigned locus_base = 0;
        fasta(genome.fasta_path, [&](const auto &name, const auto &sequence) {
            auto extended = genome.circular.contains(name) ? sequence + sequence.substr(0, k - 1) : std::string{};
            std::string_view bases = extended.empty() ? std::string_view(sequence) : std::string_view(extended);
            windows(bases, [&](Key key, size_t position) {
                if (!filter.contains(key)) return;
                auto it = index.find(key);
                if (it == index.end()) return;
                if (genome.taxon != int(taxon_of(it->second)) ||
                    (genome.taxon < 8 && locus_of(it->second) != locus_base + position / 1000))
                    index.erase(it);
            });
            if (genome.taxon >= 0 && genome.taxon < 8)
                locus_base += (sequence.size() + 999) / 1000;
        });
        std::cerr << "Applied exclusion panel " << genome.taxon << ", " << index.size() << " markers left\n";
    }
    std::vector<std::pair<Key, uint32_t>> ordered(index.begin(), index.end());
    std::sort(ordered.begin(), ordered.end());
    std::ofstream handle(output, std::ios::binary);
    for (const auto &[key, code] : ordered) {
        handle.write(reinterpret_cast<const char *>(&key), sizeof key);
        handle.write(reinterpret_cast<const char *>(&code), sizeof code);
    }
    if (!handle) throw std::runtime_error("Failed to write index");
}

struct Evidence {
    uint64_t reads = 0;
    std::array<std::unordered_set<unsigned>, 4> loci;
    std::array<uint64_t, 4> typed_reads{};
};
struct Summary {
    uint64_t reads = 0;
    std::array<Evidence, 11> taxa;
};

void score(const std::string &path, uint64_t skip) {
    std::ifstream handle(path, std::ios::binary);
    Markers index;
    index.reserve(8000000);
    Filter filter;
    Key key;
    uint32_t code;
    while (handle.read(reinterpret_cast<char *>(&key), sizeof key)) {
        if (!handle.read(reinterpret_cast<char *>(&code), sizeof code))
            throw std::runtime_error("Partial index entry");
        index.emplace(key, code);
        filter.add(key);
    }
    if (!handle.eof() || handle.gcount() || index.empty()) throw std::runtime_error("Invalid index");
    Summary summaries[2];
    std::string read;
    std::vector<std::pair<Key, uint32_t>> support;
    while (std::getline(std::cin, read)) {
        support.clear();
        windows(read, [&](Key candidate, size_t) {
            if (!filter.contains(candidate)) return;
            auto found = index.find(candidate);
            if (found != index.end()) support.push_back(*found);
        });
        auto count = ++summaries[0].reads;
        if (count > skip) ++summaries[1].reads;
        if (support.size() < 2) continue;
        std::sort(support.begin(), support.end());
        support.erase(std::unique(support.begin(), support.end()), support.end());
        for (unsigned panel = 0; panel < 2; ++panel) {
            unsigned taxon = 11;
            bool mixed = false;
            std::array<unsigned, 4> counts{};
            for (const auto &[word, observed] : support) {
                auto candidate = taxon_of(observed);
                if ((candidate >= 8) != bool(panel)) continue;
                if (taxon != 11 && taxon != candidate) {
                    mixed = true;
                    break;
                }
                taxon = candidate;
                ++counts[type_of(observed)];
            }
            if (mixed || counts[0] + counts[1] + counts[2] + counts[3] < 2) continue;
            for (unsigned part = 0; part < (count > skip ? 2u : 1u); ++part) {
                auto &evidence = summaries[part].taxa[taxon];
                ++evidence.reads;
                for (unsigned type = 0; type < 4; ++type)
                    if (counts[type] >= 2) ++evidence.typed_reads[type];
                for (const auto &[word, observed] : support)
                    if (taxon_of(observed) == taxon && counts[type_of(observed)] >= 2)
                        evidence.loci[type_of(observed)].insert(locus_of(observed));
            }
        }
    }
    if (!std::cin.eof() || summaries[0].reads < skip) throw std::runtime_error("Incomplete read stream");
    for (const auto &summary : summaries) {
        std::cout << summary.reads << '\n';
        for (const auto &evidence : summary.taxa) {
            std::cout << evidence.reads;
            for (unsigned type = 0; type < 4; ++type) {
                std::vector<unsigned> loci(evidence.loci[type].begin(), evidence.loci[type].end());
                std::sort(loci.begin(), loci.end());
                std::cout << '\t' << evidence.typed_reads[type] << ':';
                for (auto locus : loci) std::cout << locus << ',';
            }
            std::cout << '\n';
        }
    }
}

int main(int argc, char **argv) {
    try {
        if (argc != 4) throw std::runtime_error("Expected build or score and two arguments");
        std::string mode = argv[1];
        if (mode == "build") build(argv[2], argv[3]);
        else if (mode == "score") score(argv[2], std::stoull(argv[3]));
        else throw std::runtime_error("Unknown marker operation");
        return 0;
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

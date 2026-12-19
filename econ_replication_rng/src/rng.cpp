// Build with clang++ -std=c++17 -O3.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <random>
#include <vector>

static constexpr uint64_t multiplier = 0x9e3779b185ebca87ULL;
static constexpr uint32_t default_seed = 123456789;
static constexpr size_t width = 8;

static uint32_t bits(float value) {
    uint32_t word;
    std::memcpy(&word, &value, sizeof word);
    return word;
}

struct Kiss32 {
    uint32_t x, y = 521288629u, z = 362436069u, w = 2262615u;
    uint32_t raw() {
        x = 69069u * x + 1234567u;
        y ^= y << 13;
        y ^= y >> 17;
        y ^= y << 5;
        z = 65184u * (z & 65535u) + (z >> 16);
        w = 63663u * (w & 65535u) + (w >> 16);
        return x + y + z + (w << 16);
    }
    double next() {
        uint32_t value;
        do { value = raw(); } while (!value);
        return value * 0x1p-32;
    }
    explicit Kiss32(uint32_t seed) : x(seed) {
        if (seed != default_seed)
            for (int i = 0; i < 100; ++i) raw();
    }
};

struct Mt64 {
    std::mt19937_64 engine;
    explicit Mt64(uint32_t seed) : engine(seed) {}
    double next() {
        uint64_t value;
        do { value = engine() >> 11; } while (!value);
        return value * 0x1p-53;
    }
};

extern "C" void prefix(int engine, uint32_t seed, double *out, size_t n) {
    Kiss32 kiss(seed);
    Mt64 mt(seed);
    for (size_t i = 0; i < n; ++i)
        out[i] = engine == 0 ? kiss.next() : mt.next();
}

struct Entry {
    uint64_t hash;
    uint32_t end;
    bool operator<(const Entry &other) const { return hash < other.hash; }
};

class Index {
public:
    explicit Index(const uint32_t *values, size_t count) : values(values), bloom(1 << 24) {
        for (size_t i = 0; i < width; ++i) power *= multiplier;
        uint64_t hash = 0;
        size_t valid = 0;
        for (size_t i = 0; i < count; ++i) {
            hash = push(hash, values[i], i >= width ? values[i-width] : 0);
            valid = values[i] ? valid + 1 : 0;
            if (valid >= width) {
                entries.push_back({hash, static_cast<uint32_t>(i)});
                bloom[slot(hash)] = 1;
            }
        }
        std::sort(entries.begin(), entries.end());
    }

    void verify(uint64_t hash, const uint32_t *ring, size_t end,
                const char *name, uint32_t seed, FILE *out) const {
        if (!bloom[slot(hash)]) return;
        auto found = std::lower_bound(entries.begin(), entries.end(), Entry{hash, 0});
        for (; found != entries.end() && found->hash == hash; ++found) {
            size_t start = found->end + 1 - width;
            bool match = true;
            for (size_t i = 0; i < width; ++i) {
                if (values[start+i] != ring[(end+1+i) % width]) {
                    match = false;
                    break;
                }
            }
            if (match) std::fprintf(out, "%zu\t%s\t%u\t%zu\n", start, name, seed, end+1-width);
        }
    }

    uint64_t push(uint64_t hash, uint32_t current, uint32_t old) const {
        return hash * multiplier + current - power * old;
    }

private:
    static size_t slot(uint64_t hash) { return (hash ^ (hash >> 33)) & ((1 << 24)-1); }
    const uint32_t *values;
    std::vector<unsigned char> bloom;
    std::vector<Entry> entries;
    uint64_t power = 1;
};

template<typename Next>
static void stream(const Index &index, Next next, const char *name, uint32_t seed,
                   size_t draws, FILE *out) {
    uint32_t ring[width] = {};
    uint64_t hash = 0;
    for (size_t i = 0; i < draws + width - 1; ++i) {
        const size_t slot = i % width;
        uint32_t value = next(i);
        hash = index.push(hash, value, ring[slot]);
        ring[slot] = value;
        if (i + 1 >= width) index.verify(hash, ring, i, name, seed, out);
    }
}

extern "C" int scan(const uint32_t *values, size_t count, const uint32_t *seeds,
                    size_t nseeds, size_t draws, const uint32_t *r_values,
                    const char *output) {
    if (count > UINT32_MAX) return 1;
    FILE *out = std::fopen(output, "w");
    if (!out) return 2;
    Index index(values, count);
    for (size_t i = 0; i < nseeds; ++i) {
        Kiss32 kiss(seeds[i]);
        stream(index, [&](size_t) { return bits(kiss.next()); }, "kiss32", seeds[i], draws, out);
        Mt64 mt(seeds[i]);
        stream(index, [&](size_t) { return bits(mt.next()); }, "mt64", seeds[i], draws, out);
    }
    if (r_values)
        stream(index, [&](size_t i) { return r_values[i]; }, "r_mt", 1, draws, out);
    return std::fclose(out);
}

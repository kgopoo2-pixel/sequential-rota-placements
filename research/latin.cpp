// Signed and unsigned completions of two-row Latin rectangles (n = 4, 6, 8).
// Graph keys contain every labelled adjacency bit. Isomorphisms carry an explicit sign.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using Mask = unsigned;
using Key = std::uint64_t;
using Graph = std::array<Mask, 8>;
using Order = std::array<int, 8>;
using Integer = std::int64_t;

static std::array<int,256> bits{};
static Key encode(const Graph& graph, int n) {
    Key key = 0;
    for (int j = 0; j < n; ++j) key |= Key(graph[j]) << (8*j);
    return key;
}
static int parity(const Order& p, int n) {
    int sign = 1;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < i; ++j)
            if (p[j] > p[i]) sign = -sign;
    return sign;
}
static void add(Integer& a, Integer b) {
    if ((b > 0 && a > std::numeric_limits<Integer>::max() - b) ||
        (b < 0 && a < std::numeric_limits<Integer>::min() - b))
        throw std::overflow_error("integer addition");
    a += b;
}
struct Value {
    Integer signed_count = 0;
    Integer all = 0;
};
static Value transported(Value value, int factor) {
    if (factor < 0) {
        if (value.signed_count == std::numeric_limits<Integer>::min())
            throw std::overflow_error("negation");
        value.signed_count = -value.signed_count;
    }
    return value;
}
struct Map {
    Graph image{};
    int factor = 1;
};

class Normalizer {
    int n, degree;
    const Graph& source;
    Order left{}, best_left{}, best_right{};
    Graph best{};
    bool found = false;

    void leaf(const Order& right, int used, Mask remaining) {
        Order inverse{}, full_left = left;
        Graph words{}, image{};
        for (int j = 0; j < n; ++j) inverse[right[j]] = j;
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (source[i] & (1u << j)) words[i] |= 1u << inverse[j];
        int end = used;
        for (int i = 0; i < n; ++i)
            if (remaining & (1u << i)) full_left[end++] = i;
        std::sort(full_left.begin()+used, full_left.begin()+n,
                  [&](int a, int b) { return words[a] != words[b] ? words[a] > words[b] : a < b; });
        for (int i = 0; i < n; ++i) image[i] = words[full_left[i]];
        if (!found || image > best) {
            found = true;
            best = image;
            best_left = full_left;
            best_right = inverse;
        }
    }

    // Ordered cells of right vertices have identical incidences with the chosen left prefix.
    void refine(const Graph& cells, int count, int used, Mask remaining) {
        if (!remaining || count == n) {
            Order right{};
            int t = 0;
            for (int b = 0; b < count; ++b)
                for (int j = 0; j < n; ++j)
                    if (cells[b] & (1u << j)) right[t++] = j;
            leaf(right, used, remaining);
            return;
        }
        std::array<unsigned,8> scores{};
        unsigned top = 0;
        for (int i = 0; i < n; ++i) if (remaining & (1u << i)) {
            unsigned score = 0;
            for (int j = 0; j < count; ++j) {
                int length = bits[cells[j]], ones = bits[cells[j] & source[i]];
                score = (score << length) | (((1u << ones) - 1) << (length - ones));
            }
            top = std::max(top, scores[i] = score);
        }
        for (int i = 0; i < n; ++i) if ((remaining & (1u << i)) && scores[i] == top) {
            bool duplicate = false;
            for (int j = 0; j < i; ++j)
                if ((remaining & (1u << j)) && source[i] == source[j]) duplicate = true;
            if (duplicate) continue;
            Graph next{};
            int t = 0;
            for (int j = 0; j < count; ++j) {
                Mask yes = cells[j] & source[i], no = cells[j] ^ yes;
                if (yes) next[t++] = yes;
                if (no) next[t++] = no;
            }
            left[used] = i;
            refine(next, t, used+1, remaining ^ (1u << i));
        }
    }
public:
    Normalizer(const Graph& g, int order, int k) : n(order), degree(k), source(g) {}
    Map run() {
        Graph cells{};
        cells[0] = (1u << n) - 1;
        refine(cells, 1, 0, cells[0]);
        if (!found) throw std::logic_error("no relabelling");
        int sign = degree % 2 ? parity(best_left,n)*parity(best_right,n) : 1;
        for (int i = 0; i < n; ++i)
            for (int a = 0; a < n; ++a) if (source[i] & (1u << a))
                for (int b = 0; b < a; ++b)
                    if ((source[i] & (1u << b)) && best_right[b] > best_right[a]) sign = -sign;
        return {best, sign};
    }
};

class Counter {
    int n;
    std::unordered_map<Key,Map> maps;
    std::unordered_map<Key,Value> values;

    void row(const Graph& g, Graph& rest, int k, int i, Mask used, int factor, Value& total) {
        if (i == n) {
            Value child = transported(evaluate(rest,k-1),factor);
            add(total.signed_count,child.signed_count);
            add(total.all,child.all);
            ++arcs[k];
            return;
        }
        Mask choices = g[i] & ~used;
        while (choices) {
            Mask bit = choices & (0u-choices);
            choices ^= bit;
            // Earlier matching axes larger than this one, and skipped local neighbours.
            int flips = bits[used & ~(bit | (bit-1))] + bits[g[i] & (bit-1)];
            rest[i] = g[i] ^ bit;
            row(g,rest,k,i+1,used|bit,flips % 2 ? -factor : factor,total);
        }
    }
public:
    std::array<Key,9> expanded{}, arcs{};
    explicit Counter(int order) : n(order) {}
    Value evaluate(Graph g, int k) {
        if (!k) return {1,1};
        if (k==1) {
            Order q{};
            for (int i = 0; i < n; ++i) q[i] = bits[g[i]-1];
            return {parity(q,n),1};
        }
        // Sort labelled left vertices first. For equal rows this picks a stable ordering.
        int factor = 1;
        if (k%2) {
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < i; ++j) if (g[j] > g[i]) factor = -factor;
        }
        std::sort(g.begin(),g.begin()+n);
        if (k>=3) {
            Key raw = encode(g,n);
            auto it = maps.find(raw);
            if (it==maps.end()) it = maps.emplace(raw,Normalizer(g,n,k).run()).first;
            factor *= it->second.factor;
            g = it->second.image;
        }
        Key key = encode(g,n);
        auto it = values.find(key);
        if (it != values.end()) return transported(it->second,factor);
        Graph rest{};
        Value result;
        ++expanded[k];
        row(g,rest,k,0,0,1,result);
        if (result.signed_count > result.all || result.signed_count < -result.all ||
            (result.all % 2 != (result.signed_count % 2 + 2) % 2))
            throw std::logic_error("signed count outside unsigned count");
        values.emplace(key,result);
        return transported(result,factor);
    }

    Value coefficient(const std::vector<int>& parts) {
        Graph g{};
        const Mask full = (1u << n)-1;
        int start = 0, factor = 1;
        for (int len : parts) {
            if (len==1) return {0,0};
            for (int t = 0; t < len; ++t) {
                int j = start+t, v = start+(t+1)%len;
                g[j] = full ^ (1u<<j) ^ (1u<<v);
                if ((j + v - int(j<v))%2) factor = -factor;
            }
            start += len;
        }
        if (start!=n) throw std::logic_error("order");
        return transported(evaluate(g,n-2),factor);
    }
};

int main(int argc,char** argv) {
    if (argc!=2) return 1;
    for (int i = 1; i < 256; ++i) bits[i] = bits[i>>1]+(i&1);
    std::ofstream out(argv[1]);
    if (!out) return 2;
    for (int n : {4,6,8}) {
        Counter count(n);
        std::vector<std::vector<int>> classes;
        if (n==4) classes={{2,2},{4}};
        if (n==6) classes={{2,2,2},{2,4},{3,3},{6}};
        if (n==8) classes={{2,2,2,2},{2,2,4},{2,3,3},{2,6},{3,5},{4,4},{8}};
        for (const auto& parts : classes) {
            auto v = count.coefficient(parts);
            out << n << ' ';
            for (int a:parts) out << a;
            out << ' ' << v.signed_count << ' ' << v.all << '\n';
            out.flush();
        }
        for (int k=2;k<=n-2;++k)
            std::cout << n << " degree " << k << " expanded " << count.expanded[k]
                      << " matching transitions " << count.arcs[k] << '\n';
    }
    return out ? 0 : 3;
}

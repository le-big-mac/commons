// plain2.cpp R B -- a second plain exhaustive search of Chomp (memoised), for middle-sized boxes.
// Written apart from fb.c: no f-table, no ranks; a position is its row lengths packed into 64 bits,
// and a hash map remembers whether the player to move wins.
// Prints one line per bar a x b (2 <= a <= R, 1 <= b <= B):  a b count : i,j i,j ...
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <unordered_map>
#include <vector>
#include <algorithm>

static int R, B, bits;
static std::unordered_map<uint64_t, char> memo;

static uint64_t pack(const int *r) {
    uint64_t k = 0;
    for (int i = 0; i < R; i++) k = (k << bits) | (uint64_t)r[i];
    return k;
}

static bool mover_wins(const int *r) {
    uint64_t key = pack(r);
    auto it = memo.find(key);
    if (it != memo.end()) return it->second;
    bool win = false;
    int s[64];
    for (int i = 0; i < R && !win; i++)
        for (int j = 0; j < r[i] && !win; j++) {
            if (i == 0 && j == 0) continue;  // the poison
            for (int k = 0; k < R; k++) s[k] = (k < i) ? r[k] : std::min(r[k], j);
            if (!mover_wins(s)) win = true;
        }
    memo[key] = win;
    return win;
}

int main(int argc, char **argv) {
    R = atoi(argv[1]);
    B = atoi(argv[2]);
    bits = 1;
    while ((1 << bits) <= B) bits++;
    if (R * bits > 64 || R > 64) { fprintf(stderr, "box too large to pack\n"); return 2; }
    int r[64], s[64];
    for (int a = 2; a <= R; a++)
        for (int b = 1; b <= B; b++) {
            for (int k = 0; k < R; k++) r[k] = (k < a) ? b : 0;
            std::vector<std::pair<int, int>> wins;
            for (int i = 0; i < a; i++)
                for (int j = 0; j < b; j++) {
                    if (i == 0 && j == 0) continue;
                    for (int k = 0; k < R; k++) s[k] = (k < i) ? r[k] : std::min(r[k], j);
                    if (!mover_wins(s)) wins.push_back({i + 1, j + 1});
                }
            printf("%d %d %zu :", a, b, wins.size());
            for (auto &w : wins) printf(" %d,%d", w.first, w.second);
            printf("\n");
        }
    fprintf(stderr, "positions remembered: %zu\n", memo.size());
    return 0;
}

// Verify each chosen orbit by enumerating physical permutations for the given test array itself.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <stdexcept>
#include <unordered_map>
#include <vector>
using Word=std::array<int,6>;
static int sgn(const Word& w){
    int s=1;for(int j=0;j<6;++j)for(int k=j+1;k<6;++k)if(w[j]>w[k])s=-s;
    return s;
}
struct Cell {int sign=0,pair=0;};
static Cell cells[6][6][6][6];
static std::array<std::array<int,2>,15> axes;
static int three[15][15][15];
static int base3[15];
static std::unordered_map<int,int> mixed;
static void prepare(){
    int e=0,power=1;
    for(int a=0;a<6;++a)for(int b=a+1;b<6;++b){
        axes[e]={a,b};base3[e++]=power;power*=3;
    }
    for(int i=0;i<15;++i)for(int j=0;j<15;++j)for(int k=0;k<15;++k){
        Word w={axes[i][0],axes[i][1],axes[j][0],axes[j][1],axes[k][0],axes[k][1]};
        unsigned m=0;for(int x:w)m|=1u<<x;
        three[i][j][k]=m==63?sgn(w):0;
    }
    Word p={0,1,2,3,4,5};
    do{
        if(p[4]>p[5])continue;
        auto pos=std::find(axes.begin(),axes.end(),std::array<int,2>{p[4],p[5]})-axes.begin();
        cells[p[0]][p[1]][p[2]][p[3]]={sgn(p),static_cast<int>(pos)};
    }while(std::next_permutation(p.begin(),p.end()));
}
static int pf_mixed(const Word& edges,int tag){
    // Each axis is absent in two columns. No edge occurs more than twice,
    // so the base-three tag identifies the full multiset of missing pairs.
    auto it=mixed.find(tag);if(it!=mixed.end())return it->second;
    int val=0;
    for(int i=1;i<5;++i)for(int j=i+1;j<6;++j){
        int rest[3],n=0;
        for(int k=1;k<6;++k)if(k!=i&&k!=j)rest[n++]=edges[k];
        val+=2*three[edges[0]][edges[i]][edges[j]]*three[rest[0]][rest[1]][rest[2]];
    }
    // Direct Leibniz expansion with two orientations per edge.
    int direct=0;
    for(int mask=0;mask<64;++mask){
        Word source{},target{};unsigned left=0,right=0;int s=1;
        for(int j=0;j<6;++j){
            int flip=(mask>>j)&1;
            if(flip)s=-s;
            source[j]=axes[edges[j]][flip];target[j]=axes[edges[j]][1-flip];
            left|=1u<<source[j];right|=1u<<target[j];
        }
        if(left==63 && right==63)direct+=s*sgn(source)*sgn(target);
    }
    if(direct!=val)throw std::runtime_error("Pfaffian / Leibniz disagreement");
    mixed.emplace(tag,val);return val;
}
struct Choice {Word word;std::uint64_t bits;int sign,coset;};
int main(int argc,char** argv){
    if(argc!=4)return 1;
    std::ifstream group(argv[1]),input(argv[2]);std::ofstream out(argv[3],std::ios::binary);
    if(!group||!input||!out)return 2;
    prepare();
    std::array<int,720> cosets;for(int& a:cosets)group>>a;
    std::vector<int> orbits(36*36*36);for(int& k:orbits)group>>k;
    int count;group>>count;
    if(!group||count<=0)return 3;
    if(count!=36)return 3;
    for(int x:cosets)if(x<0 || x>=36)return 3;
    for(int x:orbits)if(x<0 || x>count)return 3;
    for(;;){
        std::array<Word,4> w{};
        if(!(input>>w[0][0]))break;
        for(int k=1;k<24;++k)input>>w[k/6][k%6];
        if(!input)return 4;
        int hist[6]={};for(auto& r:w)for(int v:r){if(v<0||v>=6)return 5;++hist[v];}
        for(int v:hist)if(v!=4)return 6;
        std::uint64_t first=0;
        for(int j=0;j<6;++j)first|=std::uint64_t(1)<<(6*j+w[0][j]);
        std::array<std::vector<Choice>,3> rows;
        for(int r=0;r<3;++r){
            Word p={0,1,2,3,4,5};int pi=0;
            do{
                Choice a{};a.coset=cosets[pi++];a.sign=sgn(p);
                for(int j=0;j<6;++j){
                    a.word[j]=w[r+1][p[j]];
                    a.bits|=std::uint64_t(1)<<(6*j+a.word[j]);
                }
                if(!(first&a.bits))rows[r].push_back(a);
            }while(std::next_permutation(p.begin(),p.end()));
        }
        std::vector<std::int64_t> accum(count+1,0);
        for(const auto& a:rows[0])for(const auto& b:rows[1]){
            if(a.bits&b.bits)continue;
            auto taken=a.bits|b.bits;
            const auto offset=36*(36*a.coset+b.coset);
            for(const auto& c:rows[2]){
                if(taken&c.bits)continue;
                int index=orbits[offset+c.coset];
                if(!index)continue;
                int orient=a.sign*b.sign*c.sign;
                int tag=0;
                Word edges{};
                for(int j=0;j<6;++j){
                    auto h=cells[w[0][j]][a.word[j]][b.word[j]][c.word[j]];
                    orient*=h.sign;
                    edges[j]=h.pair;tag+=base3[h.pair];
                }
                accum[index]+=orient*pf_mixed(edges,tag);
            }
        }
        for(int i=1;i<=count;++i)out<<accum[i]<<(i==count?'\n':'\t');
    }
    return input.eof()&&out?0:7;
}

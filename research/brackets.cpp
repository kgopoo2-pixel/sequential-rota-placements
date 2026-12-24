// Signed H^4 and pair-preserving row averages of products of four ordinary determinants.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <vector>
#include <utility>
using Word=std::array<int,6>;
using Four=std::array<Word,4>;
struct Part{unsigned key;int sign;};
static int merge_sign[64][64];
static std::vector<std::pair<Word,int>> H;
static int parity(const Word& w) {
    int s=1;for(int i=0;i<6;++i)for(int j=0;j<i;++j)if(w[j]>w[i])s=-s;
    return s;
}
static void prepare(){
    for(int x=0;x<64;++x)for(int y=0;y<64;++y){
        int s=1;for(int i=0;i<6;++i)if(x>>i&1)for(int j=0;j<i;++j)if(y>>j&1)s=-s;
        merge_sign[x][y]=s;
    }
    for(int a=1;a<=4;++a)for(int b=0;b<5;++b){
        Word w{};for(int i=0;i<5;++i)w[i]=(a*i+b)%5;w[5]=5;
        H.emplace_back(w,parity(w));
    }
}
using Choices=std::vector<Part>;
static Choices local(const Word& diagram,const Word& source) {
    Choices vals;
    for(auto& hs:H){
        // Six consecutive bits per determinant mark the axes already used.
        unsigned key=0;int s=hs.second;
        for(int j=0;j<6;++j){
            int c=diagram[j],a=source[hs.first[j]];
            if(c<0 || c>3 || a<0 || a>5)throw 1;
            unsigned x=1u<<a,old=(key>>(6*c))&63;
            if(old&x){s=0;break;}
            s*=merge_sign[old][x];
            key|=x<<(6*c);
        }
        if(s)vals.push_back({key,s});
    }
    return vals;
}
static int ordered_merge(unsigned x,unsigned y){
    int s=1;
    for(int c=0;c<4;++c){s*=merge_sign[x&63][y&63];x>>=6;y>>=6;}
    return s;
}
class Evaluation{
    // Runs serially. A touched-key list clears only entries used by the current contraction.
    std::vector<int> first;
    std::vector<unsigned> touched;
    static constexpr unsigned full=(1u<<24)-1;
    void insert(const Choices& a,const Choices& b){
        for(auto x:a)for(auto y:b){
            if(x.key&y.key)continue;
            unsigned k=x.key|y.key;
            first[k]+=x.sign*y.sign*ordered_merge(x.key,y.key);
            touched.push_back(k);
        }
    }
    int close(const Choices& a,const Choices& b){
        int value=0;
        for(auto x:a)for(auto y:b){
            if(x.key&y.key)continue;
            unsigned k=x.key|y.key,comp=full^k;
            if(first[comp])value+=first[comp]*x.sign*y.sign*ordered_merge(x.key,y.key)*ordered_merge(comp,k);
        }
        return value;
    }
public:
    Evaluation():first(1u<<24){}
    int operator()(const Four& diag,const Four& words){
        Choices c[4][4];
        for(int i=0;i<4;++i)for(int r=0;r<4;++r)c[i][r]=local(diag[i],words[r]);
        int answer=0;
        for(int p:{0,2}){
            int q=2-p;
            insert(c[0][p],c[1][p+1]);
            insert(c[0][p+1],c[1][p]);
            answer+=close(c[2][q],c[3][q+1])+close(c[2][q+1],c[3][q]);
            for(unsigned k:touched)first[k]=0;
            touched.clear();
        }
        return (answer%3+3)%3;
    }
};
int main(int argc,char** argv){
    if(argc!=4)return 1;
    std::ifstream a(argv[1]),b(argv[2]);std::ofstream out(argv[3],std::ios::binary);
    if(!a||!b||!out)return 2;
    prepare();Evaluation value;
    auto read=[](std::istream& in){std::vector<Four> v;Four f{};
        while(in>>f[0][0]){for(int j=1;j<24;++j)in>>f[j/6][j%6];if(!in)throw 1;v.push_back(f);}return v;};
    auto words=read(a),diagrams=read(b);
    for(const auto& w:words){
        for(const auto& d:diagrams)out.put(static_cast<char>(value(d,w)));
    }
    return out?0:3;
}

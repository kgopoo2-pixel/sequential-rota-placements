// Necessary incidence conditions for a three-column obstruction, rank six.
#include "sparse.hpp"
#include <map>
const int N=6,ALL=(1<<18)-1;
int bit(int i,int c){return 1<<(3*i+c);}
int count(int m){int c=0;for(;m;m&=m-1)++c;return c;}
int coord(int m){int p=0;while((m>>p)!=1)++p;return p;}
int word(int k){
 int z=0;
 for(int i=0;i<6;i++){z|=bit(i,k%3);k/=3;}
 return z;
}
template<class F>void each(int m,F f){for(;m;m&=m-1)f(m&-m);}
struct Model:Sat{
 map<int,int> P,B;
 map<pair<int,int>,int> labels;
 vector<array<int,4>> caps;
 map<pair<int,int>,int> W;
 int X=word(0),Y=word(364),Z=word(728);
 void unit(int a){clause({a});}
 int w(int p,int q){
  auto key=make_pair(p,q);
  if(W.count(key))return W[key];
  int r=coord(q)/3;
  if(!(p&(7<<3*r)))return B.at(p|q);
  int t=var(-1);
  W[key]=t;
  clause({-t,P.at(p)});
  return t;
 }
 void same(int p,int s,int b){
  // p and s are independent fives whose union has rank five.
  each(ALL^(p|s),[&](int a){
   int u=w(p,a),v=w(s,a);
   clause({b,-P[s],-u,v});clause({b,-P[p],u,-v});
  });
 }
 void base(){
  for(int k=0;k<729;k++){
   int m=word(k);
   B[m]=var(-1,1);
   each(m,[&](int q){if(!P.count(m^q))P[m^q]=var(1);});
  }
  for(auto [m,b]:B){
   if(!(m&Z)||m==Z){ 
    each(m,[&](int u){
     int r=coord(u)/3,s=(7<<3*r)^u;
     // two labels of a row do not fit into a line, three do not fit into a plane
     each(s,[&](int x){
      V a{-b};each(m^u,[&](int h){a.push_back(w(m^h,x));});clause(a);
     });
     each(m^u,[&](int j){
      V a{-b};each(m^u^j,[&](int h){each(s,[&](int x){a.push_back(w(m^h,x));});});clause(a);
     });
    });
   }
   V high;
   each(m,[&](int q){clause({-b,P[m^q]});high.push_back(P[m^q]);});
   // all 5-deletions are independent except possibly one, or none are
   for(int j=0;j<6;j++)for(int k=0;k<j;k++){
    for(int l=0;l<6;l++)if(l!=k&&l!=j)clause({-high[l],high[k],high[j]});
   }
   each(ALL^m,[&](int a){
    int u=var(-1);labels[{m,a}]=u;
    each(m,[&](int q){
     int s=m^q,t=w(s,a);
     clause({b,-P[s],-u,t});clause({b,-t,u});
    });
   });
  }
  for(auto [p,v]:P){
   for(int C:{Y,Z}){
    V a{-v};each(C&~p,[&](int q){a.push_back(w(p,q));});clause(a);
   }
   each(p,[&](int a){
    int r=coord(a)/3;
    each((7<<3*r)^a,[&](int b){
     if(a>b)return;
     int s=p^a^b;
     int i=w(p,b),j=w(s,a);
     clause({-i,j});clause({i,-j});
     clause({P[p],-i});clause({P[s],-j});
     same(p,s,i);
    });
   });
  }
  for(auto [m,b]:B)if(m&1){
   for(int k=0;k<32;k++){
    int p=2;
    for(int i=1;i<6;i++){
     int a=(7<<3*i)&~m;
     p|=(k>>(i-1)&1)?a&(a-1):a&-a;
    }
    clause({-b,-B[p],-B[ALL^p^m]});
   }
  }
  unit(B[Y]);unit(B[Z]);unit(-B[X]);
 }
 void cards(int k){
  if(k==6)return;
  for(auto [m,b]:B){
   // if m bad with m^a independent (one such representative) and other two good
   vector<int> good;
   for(int d=0;d<32;d++){
    int s=0;
    for(int i=0;i<6;i++){
     int z=(7<<3*i)&~m;s|=d>>i&1?z&(z-1):z&-z;
    }
    int t=ALL^m^s;
    // Only need the clauses for a pure untouched column
    if(!((s==X||s==Y||s==Z)||(t==X||t==Y||t==Z)||m==X))continue;
    int v=var(-1);caps.push_back({m,s,t,v});
    clause({b,-B[s],-B[t],v});
    for(int c:{s,t})if(count(m&X)>=2||count(m&Y)>=2||count(m&Z)>=2){
     for(int h=1;h<64;h++)if(count(h)==k+1){
      int z=0;
      for(int i=0;i<6;i++)if(h>>i&1)z|=(7<<3*i)&c;
      int u=m&-m;
      for(int a=0;a<2;a++){
       int p=m^u;
       V cl{-v,-P[p]};
       each(z,[&](int q){cl.push_back(-w(p,q));});clause(cl);
       u=(m^u)&-(m^u);
      }
     }
    }
   }
  }
 }
 void hall(int c,int b){
   // c known basis, b candidate
   int s=c&~b,t=b&~c,d=count(t);
   for(int q=s;q;q=(q-1)&s)for(int r=t;r;r=(r-1)&t){
     if(count(q)+count(r)!=d+1)continue;
     V a{-B.at(b)};
     each(r,[&](int x){each(q,[&](int y){a.push_back(w(b^x,y));});});
     clause(a);
   }
 }
 void assume(int k,int e,int mode){
  cards(k);
  if(mode==2){ // maximize in-degree
   auto arc=[&](int i,int j){return -w(Y^bit(j,1),bit(i,0));};
   for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j){
    // if any arc -> 1->0, if any double center -> 1->0,2->0
    clause({-arc(i,j),arc(1,0)});
    clause({-arc(i,j),-arc(3-i-j,j),arc(2,0)});
   }
  }
  if(mode==2)clause({w(Y^2,bit(1,0)),w(Y^2,bit(2,0))});
  // X active at 0,1. First k entries of Y outside H.
  for(int t=0;t<6;t++){
   int p=X^bit(t,0);
   unit(t==e?-P[p]:P[p]);
   int a=w(X^1,bit(t,1));unit(t<k?a:-a);
  }
  if(mode==3){
   unit(-w(Y^2,bit(1,0)));unit(-w(Y^2,bit(2,0)));
   unit(w(X^1,bit(4,2))); // outsider in row 4
  }else{
   int R=7|bit(3,0)|bit(4,0)|bit(5,0);
   if(mode!=0)for(auto [b,x]:B)if((b&Z)==0||b==Z||count(b&Z)==5)hall(R,b);
   for(auto [p,v]:P){
    V a{-v};each(R&~p,[&](int q){a.push_back(w(p,q));});clause(a);
   }
  }
 }
 void vocabulary(string path){
   FILE*f=fopen(path.c_str(),"wb");assert(f);
   for(auto [p,x]:P)fprintf(f,"P %d %d\n",p,x);
   for(auto [p,x]:B)fprintf(f,"B %d %d\n",p,x);
   for(auto [p,x]:W)fprintf(f,"W %d %d %d\n",p.first,p.second,x);
   for(auto [p,x]:labels)fprintf(f,"U %d %d %d\n",p.first,p.second,x);
   for(auto a:caps)fprintf(f,"V %d %d %d %d\n",a[0],a[1],a[2],a[3]);
   assert(!fclose(f));
 }
};
int main(int argc,char**argv){
 assert(argc==5);
 int k=atoi(argv[1]),e=atoi(argv[2]),mode=atoi(argv[3]);string stem=argv[4];
 Model m;
 m.proof=fopen((stem+".rup").c_str(),"wb");assert(m.proof);
 m.base();m.assume(k,e,mode);m.vocabulary(stem+".map");
 cout<<"k "<<k<<" e "<<e<<" recipe "<<mode<<" variables "<<m.n<<" clauses "<<m.C.size()<<endl;
 int v=m.solve(160000);
 assert(!fclose(m.proof));
 cout<<(v==-1?"UNSAT":(v?"SAT":"LIMIT"))<<" conflicts "<<m.conflicts<<endl;
 return v==-1?0:7;
}

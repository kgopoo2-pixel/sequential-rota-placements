// Independent safety check. A watch can only suggest that a clause is worth reading.
// The implication rule scans the entire immutable clause before setting any literal.
#include <cstdlib>
#include <utility>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <stdexcept>
using namespace std;
using L=vector<int>;
void need(bool v){if(!v)throw runtime_error("invalid proof or input");}
struct Chain {
 int n;
 vector<L> data,occ;
 vector<pair<int,int>> link;
 vector<signed char> a;
 L trail;
 size_t cursor=0;
 long long implications=0;
 Chain(int size):n(size),occ(2*n+1),a(n+1){}
 int val(int u)const{return u>0?a[u]:-a[-u];}
 bool assign(int u){
  if(val(u))return val(u)>0;
  a[abs(u)]=u>0?1:-1;trail.push_back(u);return true;
 }
 // This is the only way of reporting a propagated contradiction or
 // extending the assignment other than by a temporary hypothesis.
 bool read(int b){
  int last=0;
  for(int x:data[b]){
    if(val(x)>0)return true;
    if(!val(x)){
      if(last)return true;
      last=x;
    }
  }
  if(last==0)return false;
  ++implications;return assign(last);
 }
 bool append(L v){
  int t=int(data.size());
  data.push_back(move(v));link.emplace_back(0,0);
  int x=0;
  for(int y:data[t])if(val(y)>=0){
    if(!x)x=y;
    else if(x!=y){
     link[t]={x,y};occ[n+x].push_back(t);occ[n+y].push_back(t);return true;
    }
  }
  return read(t);
 }
 bool run(){
  while(cursor<trail.size()){
   int u=-trail[cursor++];L& list=occ[n+u];
   for(int j=int(list.size())-1;j>=0;j--){
    int b=list[j];auto& z=link[b];
    if(z.second==u)swap(z.first,z.second);
    need(z.first==u);
    if(val(z.second)>0)continue;
    int v=0;
    for(int w:data[b])if(val(w)>=0&&w!=z.second){v=w;break;}
    if(v){
      z.first=v;occ[n+v].push_back(b);
      list[j]=list.back();list.pop_back();
    }else if(!read(b))return false;
   }
  }
  return true;
 }
 bool check(L v){
  size_t saved=trail.size();
  bool consistent=true;
  for(int t:v)if(!assign(-t)){consistent=false;break;}
  if(consistent&&run())throw runtime_error("no conflict under the negation");
  while(trail.size()>saved){a[abs(trail.back())]=0;trail.pop_back();}
  cursor=saved;
  return append(move(v))&&run();
 }
};
bool nextClause(istream&f,int n,L&v){
 int x;v.clear();
 while(f>>x){
  if(!x)return true;
  need(x>=-n&&x<=n);v.push_back(x);
 }
 need(v.empty()&&f.eof());return false;
}
int main(int argc,char**argv){
 need(argc==3);ifstream f(argv[1]),g(argv[2]);int n,m;f>>n>>m;
 need(f&&g&&n>=1&&n<=100000&&m>=1&&m<2000000);
 L v;Chain d(n);
 for(int i=0;i<m;i++){need(nextClause(f,n,v));need(d.append(v));}
 need(!nextClause(f,n,v)&&d.run());
 int proofs=0;bool consistent=true,ended=false;
 while(nextClause(g,n,v)){
   need(!ended);ended=v.empty();++proofs;
   if(consistent)consistent=d.check(v);
   else need(ended); // explicit empty line after a root contradiction
 }
 need(ended&&!consistent);
 cout<<"DIRECT PASS "<<proofs<<" lines "<<d.implications<<" unit implications"<<endl;
}

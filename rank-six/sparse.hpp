// Local Boolean exploration, one-UIP learning and watched literals. Input variables start at one.
#pragma once
#include <cstdlib>
#include <utility>
#include <iterator>
#include <algorithm>
#include <vector>
#include <iostream>
#include <cassert>
#include <string>
#include <array>
#include <cstdio>
#include <numeric>
#include <cmath>
#include <set>
#include <chrono>
using namespace std;
struct Sat {
 using V=vector<int>;
 int n=0, sent=0, initial=0;
 vector<V> C, W;
 V vals,lev,why,T,cut,marked,phase;
 vector<double> activity;
 set<pair<double,int>> Q;
 double inc=1;
 long long conflicts=0;
 bool contradiction=false;
 FILE *proof=nullptr,*input=nullptr;
 Sat(): W(2),vals(1),lev(1),why(1),marked(1),phase(1),activity(1){}
 int var(int d=-1,double prior=0){
  vals.push_back(0);lev.push_back(0);why.push_back(-1);marked.push_back(0);phase.push_back(d);
  activity.push_back(prior);W.emplace_back();W.emplace_back();
  ++n;Q.insert({prior,n});return n;
 }
 int val(int x) const {return x>0?vals[x]:-vals[-x];}
 V& watch(int x){return W[2*abs(x)+(x<0)];}
 void force(int x,int cause){
  int u=abs(x);assert(vals[u]==0);
  vals[u]=x>0?1:-1;lev[u]=(int)cut.size();why[u]=cause;T.push_back(x);
 }
 void logline(FILE *f,const V&a){
  if(f){for(int x:a)fprintf(f,"%d ",x);fprintf(f,"0\n");}
 }
 int clause(V a,bool learn=false){
  if(!learn){
   sort(a.begin(),a.end(),[](int x,int y){return abs(x)==abs(y)?x<y:abs(x)<abs(y);});
   a.erase(unique(a.begin(),a.end()),a.end());
   for(int i=1;i<(int)a.size();i++)if(a[i-1]==-a[i])return -1;
  }
  logline(learn?proof:input,a);
  if(a.empty()){contradiction=true;return -1;}
  int k=(int)C.size();
  if(a.size()==1){
   if(val(a[0])<0)contradiction=true;
   else if(!val(a[0]))force(a[0],k);
  } else {watch(a[0]).push_back(k);watch(a[1]).push_back(k);}
  C.push_back(move(a));return k;
 }
 int propagate(){
  while(sent<(int)T.size()){
   int x=-T[sent++];V &L=watch(x);
   for(int i=0;i<(int)L.size();){
    int k=L[i];V &a=C[k];
    if(a[0]==x)swap(a[0],a[1]);
    assert(a[1]==x);
    if(val(a[0])==1){i++;continue;}
    int j=2;while(j<(int)a.size()&&val(a[j])<0)++j;
    if(j<(int)a.size()){
     swap(a[1],a[j]);watch(a[1]).push_back(k);L[i]=L.back();L.pop_back();continue;
    }
    if(val(a[0])<0)return k;
    force(a[0],k);i++;
   }
  }return -1;
 }
 void cancel(int to){
  if(to>=(int)cut.size())return;
  while((int)T.size()>cut[to]){
   int u=abs(T.back());T.pop_back();phase[u]=vals[u];vals[u]=0;
   Q.insert({activity[u],u});
  }
  sent=(int)T.size();cut.resize(to);
 }
 void bump(int u){
  if(Q.erase({activity[u],u})){activity[u]+=inc;Q.insert({activity[u],u});}
  else activity[u]+=inc;
 }
 void analyze(int k){
  int path=0,t=(int)T.size(),z=0;V a(1),used;
  do{
   assert(k>=0);
   for(int x:C[k]){
    int u=abs(x);if(u==abs(z)||!lev[u]||marked[u])continue;
    marked[u]=1;used.push_back(u);bump(u);
    if(lev[u]==(int)cut.size())path++;
    else a.push_back(x);
   }
   do{assert(t>0);z=T[--t];}while(!marked[abs(z)]);
   k=why[abs(z)];
  }while(--path);
  a[0]=-z;int best=0;
  for(int i=1;i<(int)a.size();i++)if(lev[abs(a[i])]>best){
    best=lev[abs(a[i])];swap(a[i],a[1]);
  }
  for(int u:used)marked[u]=0;
  inc*=1.045;
  if(inc>1e80){
   inc*=1e-80;Q.clear();
   for(int j=1;j<=n;j++){activity[j]*=1e-80;if(!vals[j])Q.insert({activity[j],j});}
  }
  cancel(best);int lit=a[0];
  int ref=clause(move(a),true);
  if(!val(lit))force(lit,ref);
 }
 int solve(int lim=120000){
  initial=(int)C.size();long long next=128;
  while(!contradiction){
   int k=propagate();
   if(k>=0){
    conflicts++;
    if(cut.empty())break;
    if(conflicts>=lim)return 0;
    analyze(k);
   }else{
    if(conflicts>=next){cancel(0);next+=128+int(sqrt(double(next)));continue;}
    while(!Q.empty()&&vals[Q.rbegin()->second])Q.erase(prev(Q.end()));
    if(Q.empty()){
     for(auto&a:C){bool ok=false;for(int x:a)if(val(x)>0)ok=true;assert(ok);}
     return 1;
    }
    int u=Q.rbegin()->second;cut.push_back((int)T.size());force(phase[u]*u,-1);
   }
  }
  logline(proof,{});return -1;
 }
};

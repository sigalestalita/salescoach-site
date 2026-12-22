// Física da corda (PBD com colisão entre as voltas, chão e atrito).
// uso: corda entrada.txt saida.bin
// entrada: N R quadros sub iter grav atrito rigidez | N linhas x y z | K e K linhas: quadro ax ay az bx by bz (alvos das pontas; nan = solta)
#include <cstdio>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <cstdint>
struct V{double x,y,z;V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}V operator*(double s)const{return{x*s,y*s,z*s};}double n()const{return std::sqrt(x*x+y*y+z*z);}};
int main(int c,char**v){FILE*f=fopen(v[1],"r");int N,Q,S,I;double R,g,mu,rig;if(fscanf(f,"%d %lf %d %d %d %lf %lf %lf",&N,&R,&Q,&S,&I,&g,&mu,&rig)!=8)return 1;
 std::vector<V>p(N),q,v0(N);for(auto&a:p)if(fscanf(f,"%lf %lf %lf",&a.x,&a.y,&a.z)!=3)return 2;int K;if(fscanf(f,"%d",&K)!=1)return 3;struct T{double t;V a,b;};std::vector<T>k(K);for(auto&a:k)if(fscanf(f,"%lf %lf %lf %lf %lf %lf %lf",&a.t,&a.a.x,&a.a.y,&a.a.z,&a.b.x,&a.b.y,&a.b.z)!=7)return 4;fclose(f);
 double h=0;for(int i=1;i<N;i++)h+=(p[i]-p[i-1]).n();h/=N-1;int pula=(int)std::ceil(2.6*R/h);
 FILE*o=fopen(v[2],"wb");std::vector<double>w(N,1.0);double dt=1.0/24/S;
 for(int fr=0;fr<Q;fr++){for(int i=0;i<N;i++){float t[3]={(float)p[i].x,(float)p[i].y,(float)p[i].z};fwrite(t,4,3,o);}
  for(int s=0;s<S;s++){double t=fr+(double)s/S;V A{NAN,0,0},B{NAN,0,0};for(int i=0;i+1<K;i++)if(t>=k[i].t&&t<=k[i+1].t){double u=(t-k[i].t)/(k[i+1].t-k[i].t);A=k[i].a+(k[i+1].a-k[i].a)*u;B=k[i].b+(k[i+1].b-k[i].b)*u;}
   if(K&&t>k[K-1].t){A=k[K-1].a;B=k[K-1].b;}
   q=p;for(int i=0;i<N;i++){v0[i].z-=g*dt;v0[i]=v0[i]*0.9985;double L=v0[i].n();if(L>90)v0[i]=v0[i]*(90/L);p[i]=p[i]+v0[i]*dt;}
   w[0]=std::isnan(A.x)?1:0;w[N-1]=std::isnan(B.x)?1:0;if(!w[0])p[0]=A;if(!w[N-1])p[N-1]=B;
   std::vector<std::pair<int,int>>par;{std::unordered_map<int64_t,std::vector<int>>m;double cs=2.6*R;auto ch=[&](int a,int b,int d){return((int64_t)(a+4096)<<26)|((int64_t)(b+4096)<<13)|(d+4096);};
    for(int i=0;i<N;i++){int a=floor(p[i].x/cs),b=floor(p[i].y/cs),d=floor(p[i].z/cs);for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){auto it=m.find(ch(a+x,b+y,d+z));if(it!=m.end())for(int j:it->second)if(i-j>pula&&(p[i]-p[j]).n()<2.5*R)par.push_back({i,j});}m[ch(a,b,d)].push_back(i);}}
   for(int it=0;it<I;it++){
    for(int e=0;e<2;e++)for(int i=e;i+1<N;i+=2){V d=p[i+1]-p[i];double L=d.n(),W=w[i]+w[i+1];if(W==0||L<1e-9)continue;V r=d*((L-h)/L/W);p[i]=p[i]+r*w[i];p[i+1]=p[i+1]-r*w[i+1];}
    for(int i=0;i+4<N;i++){V d=p[i+4]-p[i];double L=d.n(),m=4*h*0.93,W=w[i]+w[i+4];if(W==0||L>=m||L<1e-9)continue;V r=d*(rig*(L-m)/L/W);p[i]=p[i]+r*w[i];p[i+4]=p[i+4]-r*w[i+4];}
    for(auto&z:par){int i=z.first,j=z.second;V d=p[i]-p[j];double L=d.n(),W=w[i]+w[j];if(L>=2*R||W==0||L<1e-9)continue;V r=d*((2*R-L)/L/W);p[i]=p[i]+r*w[i];p[j]=p[j]-r*w[j];}
    for(auto&a:p)if(a.z<R)a.z=R;}
   for(int i=0;i<N;i++){v0[i]=(p[i]-q[i])*(1/dt);if(p[i].z<R*1.05){double L=std::hypot(v0[i].x,v0[i].y),m=mu*std::fabs(g)*dt;double e=L>m?(L-m)/L:0;v0[i].x*=e;v0[i].y*=e;}}
  }}fclose(o);}

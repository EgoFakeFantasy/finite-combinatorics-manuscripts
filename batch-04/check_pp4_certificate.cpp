#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>
#include <omp.h>

// Independent verifier: no bit sets, no intersection/popcount, and no search
// for a witness. Each supplied witness is checked by direct point counting.
constexpr int COUNT = 15625;
constexpr int MAX_TARGET = 7;
using Polynomial = std::array<int,6>;
using Point = std::array<int,2>;

Polynomial polynomial(int number) {
    Polynomial p;
    for (int i=0;i!=6;++i) {
        p[i]=(number/([](int k){int z=1;while(k--)z*=5;return z;}(i)))%5-2;
    }
    return p;
}
int number_of(const Polynomial& p) {
    int n=0;
    for(int i=5;i>=0;--i)n=5*n+(p[i]+2);
    return n;
}
int value(const Polynomial& p, Point z) {
    int x=z[0],y=z[1];
    return p[0]+x*(p[1]+x*p[3]+y*p[4])+y*(p[2]+y*p[5]);
}
Polynomial transformed(const Polynomial& p,Point u,Point v) {
    // Recover coefficients by evaluations at 0, ±u, ±v, u+v.
    // This does not reuse the generator's coefficient transformation formula.
    const int c=value(p,{0,0});
    int pu=value(p,u), mu=value(p,{-u[0],-u[1]});
    int pv=value(p,v), mv=value(p,{-v[0],-v[1]});
    return {c,(pu-mu)/2,(pv-mv)/2,(pu+mu)/2-c,
            value(p,{u[0]+v[0],u[1]+v[1]})-pu-pv+c,(pv+mv)/2-c};
}
int representative(int n) {
    Polynomial p=polynomial(n);int smallest=n;
    for(int sx:{-1,1})for(int sy:{-1,1}) {
        auto p1=transformed(p,{sx,0},{0,sy});
        auto p2=transformed(p,{0,sy},{sx,0});
        for(int c:p1)if(c < -2 || c > 2)throw std::runtime_error("transform range");
        for(int c:p2)if(c < -2 || c > 2)throw std::runtime_error("transform range");
        smallest=std::min({smallest,number_of(p1),number_of(p2)});
    }
    return smallest;
}
uint32_t u32(const std::vector<unsigned char>& bytes,size_t& cursor) {
    if(cursor+4>bytes.size())throw std::runtime_error("short header");
    uint32_t n=0;
    for(int j=0;j<4;++j)n|=uint32_t(bytes[cursor++])<<(8*j);
    return n;
}

int main(int argc,char**argv) {
    if(argc<2){std::cerr<<"Usage: checker CERTIFICATE.bin [THREADS]\n";return 2;}
    omp_set_num_threads(argc>2?std::stoi(argv[2]):2);
    std::ifstream file(argv[1],std::ios::binary);
    if(!file){std::cerr<<"Cannot read certificate\n";return 2;}
    std::vector<unsigned char> bytes((std::istreambuf_iterator<char>(file)),{});
    try {
        if(bytes.size()<24 || std::string(bytes.begin(),bytes.begin()+8)!="PP4CERT1")
            throw std::runtime_error("bad magic");
        size_t cursor=8;
        auto m=u32(bytes,cursor),n=u32(bytes,cursor),rows=u32(bytes,cursor),quads=u32(bytes,cursor);
        if(m!=MAX_TARGET || n!=COUNT || rows!=2350 || quads!=35)
            throw std::runtime_error("wrong target or dimensions");
        std::vector<int> expected;
        for(int i=0;i<COUNT;++i)if(representative(i)==i)expected.push_back(i);
        if(expected.size()!=2350)throw std::runtime_error("orbit count");
        for(int wanted:expected)if(u32(bytes,cursor)!=uint32_t(wanted))
            throw std::runtime_error("missing, duplicated, or reordered representative");
        if(bytes.size()!=cursor+size_t(rows)*COUNT)
            throw std::runtime_error("wrong record count or trailing bytes");

        std::vector<Point> points;
        std::vector<int> radius;
        for(int y=-MAX_TARGET;y<=MAX_TARGET;++y)
            for(int x=-MAX_TARGET;x<=MAX_TARGET;++x) {
                points.push_back({x,y});radius.push_back(std::max(std::abs(x),std::abs(y)));
            }
        const size_t num_points=points.size();
        std::vector<int> values(size_t(COUNT)*num_points);
        #pragma omp parallel for schedule(static)
        for(int n2=0;n2<COUNT;++n2) {
            Polynomial q=polynomial(n2);
            for(size_t z=0;z<num_points;++z)values[size_t(n2)*num_points+z]=value(q,points[z]);
        }
        using Preimages=std::array<std::vector<int>,MAX_TARGET+1>;
        std::vector<Preimages> preimages(rows);
        for(size_t r=0;r<rows;++r) {
            Polynomial p=polynomial(expected[r]);
            for(size_t z=0;z<num_points;++z) {
                int a=value(p,points[z]);
                if(a>=1 && a<MAX_TARGET)preimages[r][a].push_back(int(z));
            }
        }
        std::vector<std::array<int,4>> tuples;
        for(int d=4;d<=MAX_TARGET;++d)for(int c=3;c<d;++c)
            for(int b=2;b<c;++b)for(int a=1;a<b;++a)tuples.push_back({a,b,c,d});
        std::sort(tuples.begin(),tuples.end()); // Generator declares lex order.
        if(tuples.size()!=35)throw std::runtime_error("quadruple enumeration");
        uint64_t bad=0,checked=0;
        std::array<uint64_t,35> histogram{};
        #pragma omp parallel for schedule(dynamic,4) reduction(+:bad,checked)
        for(int r=0;r<int(rows);++r) {
            std::array<uint64_t,35> local_hist{};
            for(int n2=0;n2<COUNT;++n2) {
                unsigned which=bytes[cursor+size_t(r)*COUNT+n2];
                if(which>=tuples.size()){++bad;continue;}
                auto t=tuples[which];
                int sizes[3]={0,0,0};
                for(int edge=0;edge<3;++edge) {
                    int a=t[edge],b=t[edge+1];
                    for(int z:preimages[r][a])
                        if(radius[z]<=b && values[size_t(n2)*num_points+z]==b)++sizes[edge];
                }
                if(!(sizes[0]<=sizes[1] && sizes[1]<=sizes[2]))++bad;
                ++local_hist[which];++checked;
            }
            #pragma omp critical
            for(size_t k=0;k<35;++k)histogram[k]+=local_hist[k];
        }
        if(bad || checked!=uint64_t(rows)*COUNT)
            throw std::runtime_error("invalid witness; bad="+std::to_string(bad));
        std::cout<<"{\n  \"status\": \"PASS\",\n  \"independent_method\": \"direct integer preimage lists, no bitsets\",\n"
            <<"  \"strict_endpoint\": 8,\n  \"all_coordinate_polynomials\": 15625,\n"
            <<"  \"canonical_first_coordinates\": 2350,\n"
            <<"  \"witnesses_checked\": "<<checked<<",\n"
            <<"  \"ordered_maps_covered\": 244140625,\n"
            <<"  \"invalid_witnesses\": 0,\n  \"witness_histogram\": [";
        for(size_t k=0;k<histogram.size();++k)std::cout<<(k?", ":"")<<histogram[k];
        std::cout<<"]\n}\n";
    } catch(const std::exception& e) {
        std::cerr<<"FAIL: "<<e.what()<<'\n';return 1;
    }
    return 0;
}

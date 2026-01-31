#include <stdio.h>
 int main(){
    int a[]={200,100,800,500,900};
    int day=0;
    for(int i=0;i<5;i++){
        if(a[i]>500){
            day++;
        }
    }
    printf("%d",day);
    return 0;
 }

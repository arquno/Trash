#include <iostream>
using namespace std ; 

void printNumber (int i) {
  if(i < 1){
    return ;
  }

  cout << i << endl ;
  printNumber(i-1);
}

int main () {
  printNumber(4);
  return 0;
}
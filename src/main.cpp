#include <Eigen/Dense>
#include <iostream>

int main(){
  Eigen::Vector2d pos(3.0,4.0);
  std::cout << pos.norm() << std::endl;

}
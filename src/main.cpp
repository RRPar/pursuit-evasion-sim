//2D Vector Math (addition, norm, normalization)
#include <Eigen/Dense>
//Input Output Stream
#include <iostream>
//Output File Stream
#include <fstream>

int main(){
  //Creates a new file and makes a data pipe
  std::ofstream file("traj_2d.csv");

  /*
    Pushes data into the file:
      t = time
      tx/ty = target x/y
      ix/iy = interceptor x/y

    Python's text loader skips the first text line and only reads numbers.
  */
  file << "t, tx, ty, ix, iy, tv, iv\n";

  //Initalization
  //Simulated clock
  double t = 0.0;
  //Fixed Euler Integration timestep (currently 100Hz update rate)
  double dt = 0.01;
  //distance between the 2 drones(meters)
  double dist_between = 0.0;
  //Interception occurs inside a (meters)(ex:Explosion)
  double hit_radius = 0.5;
  //The speed(scalar) of the drone that is intercepting(m/s)
  double interceptor_speed = 35.0;

  //Difference in position as a vector
  Eigen::Vector2d los;
  //Velocity Vector of the interceptor
  Eigen::Vector2d interceptor_vel;
  //Position vector of the interceptor
  Eigen::Vector2d interceptor_pos(0.0, 0.0);
  //Constant velocity vector of the target drone
  Eigen::Vector2d target_vel(20.0, 0.0);
  //Position vector of the target drone
  Eigen::Vector2d target_pos(0.0, 500.0);

  //Run Sim for 60s preventing infinite loop
  while (t <= 60.0){
    //Compute Line of Sight (LoS) vector pointing from interceptor to target
    los = target_pos - interceptor_pos;
    //Calculate scalar Euclidean distance (magnitude of LoS vector) in meters
    dist_between = los.norm();
    //Uses the unit vector(.normalized()) and interceptor speed to calculate new interceptor velocity vector;
    interceptor_vel = los.normalized() * interceptor_speed;
    //Log current timestep state
    file << t << "," << target_pos.x() << "," << target_pos.y() << "," << interceptor_pos.x() << "," << interceptor_pos.y() << "," << target_vel.norm() << "," << interceptor_vel.norm() << '\n';
    //Check if interceptor entered the hit radius
    if (dist_between <= hit_radius){
      //Print time it took and final miss distance before exiting the loop
      std::cout << "Hit at t = " << t << "s, distance = " << dist_between << "m\n";
      break;
    }
    //Advance the target's position using forward Euler numerical integration (x = prev x + v*dt)
    target_pos += target_vel * dt;
    //Advance the interceptor's position using forward Euler numerical integration
    interceptor_pos += interceptor_vel * dt;
    //Update Sim clock by dt
    t += dt;
  }
  file.close();

  return 0;
};
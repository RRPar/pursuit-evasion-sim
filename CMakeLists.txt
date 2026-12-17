#Only uses C++20 CMake features so no warnings
cmake_minimum_required(VERSION 3.14)

#Names my project and tells CMake to use a C++ compiler
project(pursuit_evasion_sim CXX)

#Force compiler to use C++20, nothing older
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

#searches for the libeigen3-dev, if not found, everything stops
find_package(Eigen3 REQUIRED)

#Tells CMake to compile src/main.cpp into a program named sim
add_executable(sim src/main.cpp)

#Gives sim access to Eigen's vector math headers
target_link_libraries(sim PRIVATE Eigen3::Eigen)

#Any compiler warnings are treated as errors(clean, bug free)
target_compile_options(sim PRIVATE -Wall -Wextra -Werror)
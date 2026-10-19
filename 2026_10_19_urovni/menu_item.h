#pragma once
#include <cstddef>

struct MenuItem {
    const char* title;                          
    const MenuItem* (*func)(const MenuItem*);   
                                              
    const MenuItem* parent;                  
    const MenuItem* const* children;         
    std::size_t childrenCount;                 
};

int i1
char* ptr
char c1
double d
int i2
char c2
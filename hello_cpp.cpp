#include <iostream>
#include <string>
void say_hello(std::string name)
{
    std::cout << "Hello,Iam" << name << ",Iamreadyforbattle!" << std::endl;
}

int main()
{
    std::string name = "Hotpot_Starter";
    say_hello(name);
    return 0;
} 
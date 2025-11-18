from audioop import mul


class MathFunction:
    def __init__(self, name:str, content:str, default_parameter:str) -> None:
        self.name = name.strip()
        self.content = content.strip()
        self.parameter = default_parameter.strip()

    def __init__(self, name: str) -> None:
        eq_signs = name.count("=")
        if(eq_signs > 1):
            print("error: too many eq signs")
            return
        else:
            if(eq_signs == 1):
                equasion_splitting = name.split("=")
                self.name = equasion_splitting[0].split("(")[0]
                self.content = equasion_splitting[1].strip()
                self.parameter = name.split("(")[1].split(")")[0].strip()
            elif(eq_signs == 0):
                self.name = "f"
                self.content = name.strip()
                self.parameter = "x"
            else:
                print("error: unknown number of eq signs")
                return
    
    def __str__(self) -> str:
        return f"{self.name}({self.parameter}) = {self.content}"

    def calc(self, number) -> float:
        plus_signs = self.content.split("+")
        count = 0
        for sign in plus_signs:
            if sign.strip() == self.parameter:
                count += number
            else:
                count += int(sign)
        return count


def main():
    f1  = MathFunction("f(x) = x + 5 + 17")
    print(f1.calc(5))

if "__main__" == __name__:
    main()
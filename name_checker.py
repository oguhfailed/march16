def is_vivek(name):
    return name.strip().lower() == "vivek"


if __name__ == "__main__":
    name = input("Enter a name: ")
    if is_vivek(name):
        print("Yes, the name is Vivek!")
    else:
        print("No, the name is not Vivek.")

from generators.bootstrap_generator import BootstrapGenerator


def menu():

    print("=" * 55)
    print("           BEML Studio v0.1")
    print("=" * 55)

    print("1. Bootstrap BEML Core")
    print("2. Exit")

    choice = input("\nSelect Option : ")

    if choice == "1":

        BootstrapGenerator().bootstrap()

    else:

        print("\nGoodbye.")


if __name__ == "__main__":
    menu()
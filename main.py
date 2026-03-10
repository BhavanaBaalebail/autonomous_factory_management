from factory.production_line import ProductionLine


def main():

    factory = ProductionLine()

    print("\nFactory Owner: Starting smartphone frame production\n")

    factory.start_factory()


if __name__ == "__main__":
    main()
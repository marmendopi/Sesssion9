def bond_greet(name):
    """
    Returns the bong greet:
    :param name: the name to use
    :return: string
    """
    return f"The name is: {name}"


def create_bond_name(first_name = "James", last_name= "Bond"):
    """
        Returns the bong greet:
        :param name: the name to use
        :param last_name:
        :return:
        """
    return f" {last_name}, {first_name} {last_name}"
last_name = "Marchese"
first_name = "Angelica"
print(bond_greet(create_bond_name(first_name, last_name)))
print(bond_greet(create_bond_name(first_name)))

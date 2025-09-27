FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH) :
    """ Read a  text file and return a list
    of to-to items.
    """
    with open(filepath , 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg , filepath=FILEPATH):
    """write the to-d- items list in text file."""
    with open('todos.txt', 'w') as file:
        file.writelines(todos_arg)

print(__name__)
if __name__ == "__main__" :
    print("hello")
    print(get_todos())
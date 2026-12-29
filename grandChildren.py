def get_grandchildren(self):
27    grandchildren = []
28    for child in self.children:
29        grandchildren.extend(child.children)
30    return grandchildren

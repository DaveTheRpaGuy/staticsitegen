from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value is None:
            raise ValueError
        if self.tag is None:
            return self.value
        output = f"<{self.tag}"
        if self.props is not None:
            for prop in self.props:
                output += f' {prop}="{self.props[prop]}"'
        output += f">{self.value}</{self.tag}>"
        return output
        #if self.tag == "p":
        #    return f"<{self.tag}>{self.value}</{self.tag}>"
        #raise NotImplementedError(f"Tag <{self.tag}> not implemented")
    
    def __repr__(self):
        return f"tag: '{self.tag}'. value: '{self.value}'. props: '{self.props}'"
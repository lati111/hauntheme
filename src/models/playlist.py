
class playlist:
    def __init__(self, id, name, description, tags, created_at, updated_at):
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.tags = tags
        self.created_at = created_at
        self.updated_at = updated_at
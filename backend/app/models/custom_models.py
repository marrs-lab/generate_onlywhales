from pydantic import BaseModel

# CUSTOM CLASSES
# for defining three classes per table


class CustomModel(BaseModel):
    """Base model class with common features"""

    pass


class CustomModelInsert(CustomModel):
    """Base model for insert operations with common features"""

    pass


class CustomModelUpdate(CustomModel):
    """Base model for update operations with common features"""

    pass

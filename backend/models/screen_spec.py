from pydantic import BaseModel
from typing import List, Dict, Any, Optional, Literal
from enum import Enum

class ComponentType(str, Enum):
    FORM = "form"
    TABLE = "table"
    BUTTON = "button"
    INPUT = "input"
    NAVIGATION = "navigation"
    DASHBOARD = "dashboard"
    CARD = "card"
    MODAL = "modal"
    CONTAINER = "container"
    GRID = "grid"
    IMAGE = "image"
    TEXT = "text"
    GENERIC = "generic"

class ScreenType(str, Enum):
    FORM = "form"
    TABLE = "table"
    DASHBOARD = "dashboard"
    MIXED = "mixed"

class LayoutType(str, Enum):
    SINGLE_COLUMN = "single-column"
    MULTI_COLUMN = "multi-column"
    GRID = "grid"

class Theme(BaseModel):
    primary_color: str = "#3B82F6"
    secondary_color: str = "#F3F4F6"
    accent_color: str = "#10B981"
    background_color: str = "#FFFFFF"
    text_color: str = "#1F2937"
    font_family: str = "Inter"
    border_radius: str = "8px"

class Action(BaseModel):
    type: str  # "onClick", "onSubmit", "onChange"
    target: str  # Component ID or action
    parameters: Optional[Dict[str, Any]] = None

class UIComponent(BaseModel):
    id: str
    type: ComponentType
    properties: Dict[str, Any]
    layout: Dict[str, Any]
    actions: List[Action] = []
    children: List['UIComponent'] = []

class Layout(BaseModel):
    type: LayoutType
    responsive: bool = True
    columns: Optional[int] = None
    gap: str = "16px"

class ScreenSpecification(BaseModel):
    screen_type: ScreenType
    title: str
    description: str
    theme: Theme
    components: List[UIComponent]
    layout: Layout
    metadata: Dict[str, Any] = {}

# Update forward references
UIComponent.model_rebuild()

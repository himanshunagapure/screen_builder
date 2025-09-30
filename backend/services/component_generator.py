from typing import List, Dict, Any
from models.screen_spec import ScreenSpecification, UIComponent, ComponentType, Theme
import json

class ComponentGenerator:
    def __init__(self):
        self.component_templates = self._load_component_templates()
    
    async def generate_components(self, screen_spec: ScreenSpecification) -> List[Dict[str, Any]]:
        """
        Convert screen specification to React components
        """
        components = []
        
        for component in screen_spec.components:
            react_component = await self._generate_single_component(component, screen_spec.theme)
            components.append(react_component)
        
        return components
    
    async def _generate_single_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate React component for a single UI component"""
        
        component_type = component.type.value
        
        if component_type == "form":
            return self._generate_form_component(component, theme)
        elif component_type == "table":
            return self._generate_table_component(component, theme)
        elif component_type == "button":
            return self._generate_button_component(component, theme)
        elif component_type == "input":
            return self._generate_input_component(component, theme)
        elif component_type == "navigation":
            return self._generate_navigation_component(component, theme)
        elif component_type == "dashboard":
            return self._generate_dashboard_component(component, theme)
        elif component_type == "card":
            return self._generate_card_component(component, theme)
        elif component_type == "grid":
            return self._generate_grid_component(component, theme)
        elif component_type == "container":
            return self._generate_container_component(component, theme)
        elif component_type == "image":
            return self._generate_image_component(component, theme)
        elif component_type == "text":
            return self._generate_text_component(component, theme)
        else:
            return self._generate_generic_component(component, theme)
    
    def _generate_form_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate form component"""
        form_fields = []
        
        # Extract form fields from properties
        fields = component.properties.get('fields', [])
        for field in fields:
            form_fields.append({
                "type": field.get('type', 'text'),
                "name": field.get('name', 'field'),
                "label": field.get('label', 'Field'),
                "placeholder": field.get('placeholder', ''),
                "required": field.get('required', False),
                "options": field.get('options', [])
            })
        
        return {
            "id": component.id,
            "type": "form",
            "component": "Form",
            "props": {
                "fields": form_fields,
                "title": component.properties.get('title', 'Form'),
                "submitText": component.properties.get('submitText', 'Submit'),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_table_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate table component"""
        columns = component.properties.get('columns', [])
        # Normalize columns: allow ["name", ...] or [{id,label}, ...]
        column_defs = []
        normalized_columns = []
        for col in columns:
            if isinstance(col, str):
                column_defs.append({"id": col, "label": col})
                normalized_columns.append(col)
            elif isinstance(col, dict):
                cid = col.get('id') or col.get('key') or col.get('field') or col.get('name') or col.get('label') or 'col'
                label = col.get('label') or col.get('title') or cid
                column_defs.append({"id": cid, "label": label})
                normalized_columns.append(cid)
            else:
                # Fallback to string representation
                s = str(col)
                column_defs.append({"id": s, "label": s})
                normalized_columns.append(s)
        data = component.properties.get('data', [])
        
        return {
            "id": component.id,
            "type": "table",
            "component": "DataTable",
            "props": {
                "columns": normalized_columns,
                "columnDefs": column_defs,
                "data": data,
                "title": component.properties.get('title', 'Data Table'),
                "searchable": component.properties.get('searchable', True),
                "sortable": component.properties.get('sortable', True),
                "pagination": component.properties.get('pagination', True),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_button_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate button component"""
        return {
            "id": component.id,
            "type": "button",
            "component": "Button",
            "props": {
                "text": component.properties.get('text', 'Button'),
                "variant": component.properties.get('variant', 'primary'),
                "size": component.properties.get('size', 'medium'),
                "disabled": component.properties.get('disabled', False),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_input_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate input component"""
        return {
            "id": component.id,
            "type": "input",
            "component": "Input",
            "props": {
                "type": component.properties.get('type', 'text'),
                "name": component.properties.get('name', 'input'),
                "label": component.properties.get('label', 'Input'),
                "placeholder": component.properties.get('placeholder', ''),
                "required": component.properties.get('required', False),
                "value": component.properties.get('value', ''),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_navigation_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate navigation component"""
        items = component.properties.get('items', [])
        # Normalize nav items: allow ["Home", ...] or [{label, path}, ...]
        normalized_items = []
        for it in items:
            if isinstance(it, str):
                normalized_items.append({"label": it, "path": "#"})
            elif isinstance(it, dict):
                normalized_items.append({
                    "label": it.get('label') or it.get('text') or it.get('title') or 'Item',
                    "path": it.get('path') or it.get('href') or '#'
                })
            else:
                normalized_items.append({"label": str(it), "path": "#"})
        
        return {
            "id": component.id,
            "type": "navigation",
            "component": "Navigation",
            "props": {
                "items": normalized_items,
                "title": component.properties.get('title', 'Navigation'),
                "variant": component.properties.get('variant', 'horizontal'),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_dashboard_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate dashboard component"""
        widgets = component.properties.get('widgets', [])
        
        return {
            "id": component.id,
            "type": "dashboard",
            "component": "Dashboard",
            "props": {
                "widgets": widgets,
                "title": component.properties.get('title', 'Dashboard'),
                "layout": component.properties.get('layout', 'grid'),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_card_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate card component"""
        return {
            "id": component.id,
            "type": "card",
            "component": "Card",
            "props": {
                "title": component.properties.get('title', 'Card'),
                "content": component.properties.get('content', ''),
                "image": component.properties.get('image', ''),
                "actions": component.properties.get('actions', []),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_grid_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate grid wrapper. Frontend will render children; include grid props."""
        return {
            "id": component.id,
            "type": "grid",
            "component": "Grid",
            "props": {
                "columns": component.properties.get('columns', 3),
                "items": component.properties.get('items', []),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_container_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        return {
            "id": component.id,
            "type": "container",
            "component": "Container",
            "props": {
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_image_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        return {
            "id": component.id,
            "type": "image",
            "component": "Image",
            "props": {
                "src": component.properties.get('src') or component.properties.get('image', ''),
                "alt": component.properties.get('alt', ''),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }

    def _generate_text_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        return {
            "id": component.id,
            "type": "text",
            "component": "Text",
            "props": {
                "content": component.properties.get('content') or component.properties.get('text', ''),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _generate_generic_component(self, component: UIComponent, theme: Theme) -> Dict[str, Any]:
        """Generate generic component fallback"""
        return {
            "id": component.id,
            "type": component.type.value,
            "component": "Generic",
            "props": {
                "content": component.properties.get('content', 'Generic Component'),
                "theme": self._theme_to_css(theme)
            },
            "layout": component.layout,
            "actions": [action.dict() for action in component.actions]
        }
    
    def _theme_to_css(self, theme: Theme) -> Dict[str, str]:
        """Convert theme object to CSS variables"""
        return {
            "--primary-color": theme.primary_color,
            "--secondary-color": theme.secondary_color,
            "--accent-color": theme.accent_color,
            "--background-color": theme.background_color,
            "--text-color": theme.text_color,
            "--font-family": theme.font_family,
            "--border-radius": theme.border_radius
        }
    
    def _load_component_templates(self) -> Dict[str, Any]:
        """Load component templates (placeholder for future enhancement)"""
        return {
            "form": {
                "template": "form_template",
                "default_props": {}
            },
            "table": {
                "template": "table_template", 
                "default_props": {}
            }
        }

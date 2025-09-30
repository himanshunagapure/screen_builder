#import openai
import google.generativeai as genai
import json
import re
from typing import Dict, Any, Optional
from models.screen_spec import ScreenSpecification, UIComponent, ComponentType, ScreenType, Theme, Layout, LayoutType, Action
import os
from dotenv import load_dotenv

load_dotenv()

class AIProcessor:
    def __init__(self):
        #self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
    async def process_prompt(self, prompt: str, screen_type: Optional[str] = None, theme_preferences: Optional[Dict[str, str]] = None) -> ScreenSpecification:
        """
        Process natural language prompt and generate structured UI specification
        """
        
        # Extract theme preferences from prompt if not provided
        if not theme_preferences:
            theme_preferences = self._extract_theme_from_prompt(prompt)
        
        # Determine screen type if not provided
        if not screen_type:
            screen_type = self._determine_screen_type(prompt)
        
        # Create structured prompt for AI
        system_prompt = self._create_system_prompt()
        user_prompt = self._create_user_prompt(prompt, screen_type, theme_preferences)
        # Combine system and user prompts for Gemini
        full_prompt = f"{system_prompt}\n\n{user_prompt}"
        
        try:
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.2,
                    max_output_tokens=4000,
                )
            )
            
            # Parse AI response
            ai_response = ''
            try:
                ai_response = response.text or ''
            except Exception:
                # Gemini can return no quick text accessor; fall back to parts
                if getattr(response, 'candidates', None):
                    for c in response.candidates:
                        parts = getattr(c, 'content', None) and getattr(c.content, 'parts', None)
                        if parts:
                            ai_response = '\n'.join(getattr(p, 'text', '') for p in parts if getattr(p, 'text', ''))
                            if ai_response:
                                break
            
            # Debug logging
            print(f"Raw AI Response: {ai_response[:200]}...")

            screen_spec_data = None
            if ai_response:
                screen_spec_data = self._parse_ai_response(ai_response)
            if not screen_spec_data:
                # Fallback: build heuristic spec when model is blocked/empty
                print("Falling back to heuristic IR generation")
                screen_spec_data = self._fallback_ir_from_prompt(prompt, screen_type)
            
            # Create ScreenSpecification object
            screen_spec = self._create_screen_specification(screen_spec_data, prompt, theme_preferences)
            
            return screen_spec
            
        except Exception as e:
            print(f"AI processing error: {str(e)}")
            screen_spec_data = self._fallback_ir_from_prompt(prompt, screen_type or 'mixed')
            raise Exception(f"AI processing failed: {str(e)}")
    
    def _extract_theme_from_prompt(self, prompt: str) -> Dict[str, str]:
        """Extract color and theme preferences from natural language"""
        theme_preferences = {}
        
        # Color extraction patterns
        color_patterns = {
            r'blue\s*theme': '#3B82F6',
            r'red\s*theme': '#EF4444',
            r'green\s*theme': '#10B981',
            r'purple\s*theme': '#8B5CF6',
            r'teal\s*theme': '#14B8A6',
            r'grey\s*theme': '#6B7280',
            r'white\s*theme': '#FFFFFF',
            r'black\s*theme': '#1F2937'
        }
        
        prompt_lower = prompt.lower()
        for pattern, color in color_patterns.items():
            if re.search(pattern, prompt_lower):
                theme_preferences['primary_color'] = color
                break
        
        # Default theme if none found
        if 'primary_color' not in theme_preferences:
            theme_preferences['primary_color'] = '#3B82F6'
            theme_preferences['secondary_color'] = '#F3F4F6'
        
        return theme_preferences
    
    def _determine_screen_type(self, prompt: str) -> str:
        """Determine screen type from prompt content"""
        prompt_lower = prompt.lower()
        
        if any(word in prompt_lower for word in ['form', 'input', 'field', 'submit', 'register', 'login']):
            return 'form'
        elif any(word in prompt_lower for word in ['table', 'list', 'data', 'employee', 'user', 'record']):
            return 'table'
        elif any(word in prompt_lower for word in ['dashboard', 'chart', 'kpi', 'metric', 'analytics']):
            return 'dashboard'
        else:
            return 'mixed'
    
    def _create_system_prompt(self) -> str:
        return """
        You are an expert UI/UX system that outputs STRICT, VALID JSON representing a screen.
        ONLY use these component types: form, table, button, input, navigation, dashboard, card, modal, grid, container, image, text.
        DO NOT use raw HTML tags (div, span, section). If you need a wrapper, use type: "container". If a layout grid is desired, use type: "grid".

        JSON schema:
        {
          "screen_type": "form|table|dashboard|mixed",
          "title": "Screen Title",
          "description": "Brief description of the screen",
          "components": [
            {
              "id": "unique_component_id",
              "type": "form|table|button|input|navigation|dashboard|card|modal|grid|container|image|text",
              "properties": {
                // For input
                "label": "Label",
                "placeholder": "Placeholder",
                "required": true/false,
                "type": "text|email|password|number|select|checkbox|radio",
                "options": ["opt1", "opt2"],
                // For table
                "columns": ["name", "role"] OR [{"id":"name","label":"Name"}],
                "data": [{"name":"Alice", "role":"Admin"}],
                "searchable": true/false,
                // For grid
                "columns": 2|3|4,
                "items": [{"title":"Product 1","price":"$10","image":"url"}],
                // For card/image/text
                "title": "Card title",
                "content": "Card body text",
                "image": "url",
                "text": "Some text"
              },
              "layout": {
                "width": "100%|50%|33%",
                "margin": "8px|16px|24px",
                "padding": "8px|16px|24px"
              },
              "actions": [{"type":"onClick|onSubmit|onChange", "target":"action", "parameters":{}}],
              "children": []
            }
          ],
          "layout": {"type": "single-column|multi-column|grid", "responsive": true, "columns": 1|2|3, "gap": "16px"}
        }

        Rules:
        - Prefer supported component types only; avoid raw HTML tags.
        - For data tables, ensure columns are strings or objects with {id,label}.
        - For forms, include a "form" component with "properties.fields" when inputs are expected.
        - Keep output strictly valid JSON with no comments in actual output.

        Return ONLY the JSON, nothing else.
        """
    
    def _create_user_prompt(self, prompt: str, screen_type: str, theme_preferences: Dict[str, str]) -> str:
        return f"""
        Convert this natural language description into a UI specification:

        Prompt: "{prompt}"
        Screen Type: {screen_type}
        Theme Preferences: {json.dumps(theme_preferences)}

        Focus on:
        1. Identifying all UI components needed
        2. Creating proper component hierarchy
        3. Adding appropriate properties and actions
        4. Ensuring responsive design

        Respond with valid JSON only.
        """
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse AI response and extract JSON with robust cleaning"""
        try:
            # Remove markdown code blocks if present
            response = re.sub(r'```json\s*', '', response)
            response = re.sub(r'```\s*', '', response)
            
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                
                # Clean common JSON issues
                # Remove trailing commas before closing braces/brackets
                json_str = re.sub(r',(\s*[}\]])', r'\1', json_str)
                
                # Remove comments (// or /* */)
                json_str = re.sub(r'//.*?$', '', json_str, flags=re.MULTILINE)
                json_str = re.sub(r'/\*.*?\*/', '', json_str, flags=re.DOTALL)
                
                return json.loads(json_str)
            else:
                # Fallback: try to parse entire response
                return json.loads(response)
                
        except json.JSONDecodeError as e:
            print(f"JSON Parse Error: {str(e)}")
            print(f"Problematic response: {response[:500]}...")
            # Return None to trigger fallback instead of raising
            return None
    
    def _validate_and_fix_spec(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate and auto-fix common issues in parsed spec"""
        
        # Ensure required top-level keys
        data.setdefault('screen_type', 'mixed')
        data.setdefault('title', 'Generated Screen')
        data.setdefault('description', '')
        data.setdefault('components', [])
        data.setdefault('layout', {'type': 'single-column', 'responsive': True, 'columns': 1, 'gap': '16px'})
        
        # Fix components
        for comp in data.get('components', []):
            comp.setdefault('id', f"comp_{hash(str(comp))}")
            comp.setdefault('type', 'container')
            comp.setdefault('properties', {})
            comp.setdefault('layout', {})
            comp.setdefault('actions', [])
            comp.setdefault('children', [])
            
            # Fix form components specifically
            if comp.get('type') == 'form':
                if 'fields' not in comp['properties']:
                    comp['properties']['fields'] = []
                if 'submitText' not in comp['properties']:
                    comp['properties']['submitText'] = 'Submit'
        
        return data

    def _create_screen_specification(self, data: Dict[str, Any], original_prompt: str, theme_preferences: Dict[str, str]) -> ScreenSpecification:
        """Create ScreenSpecification object from parsed data"""
        
        # Validate and fix the spec first
        data = self._validate_and_fix_spec(data)

        # Create theme
        theme = Theme(
            primary_color=theme_preferences.get('primary_color', '#3B82F6'),
            secondary_color=theme_preferences.get('secondary_color', '#F3F4F6'),
            accent_color=theme_preferences.get('accent_color', '#10B981'),
            background_color=theme_preferences.get('background_color', '#FFFFFF'),
            text_color=theme_preferences.get('text_color', '#1F2937'),
            font_family=theme_preferences.get('font_family', 'Inter')
        )
        
        # Create layout
        layout = Layout(
            type=LayoutType(data.get('layout', {}).get('type', 'single-column')),
            responsive=data.get('layout', {}).get('responsive', True),
            columns=data.get('layout', {}).get('columns', 1),
            gap=data.get('layout', {}).get('gap', '16px')
        )
        
        # Create components (recursive with children)
        def normalize_type(t: str) -> str:
            t = (t or '').lower()
            mapping = {
                'div': 'container',
                'section': 'container',
                'row': 'container',
                'col': 'container',
                'image': 'image',
                'img': 'image',
                'text': 'text',
                'heading': 'text',
                'grid': 'grid',
                'card': 'card',
            }
            valid_values = [ct.value for ct in ComponentType]
            return mapping.get(t, t if t in valid_values else 'generic')

        def build_component(comp_data: Dict[str, Any]) -> UIComponent:
            children_data = comp_data.get('children', []) or []
            component = UIComponent(
                id=comp_data.get('id', 'component'),
                type=ComponentType(normalize_type(comp_data.get('type', 'generic')) if normalize_type(comp_data.get('type', 'generic')) in [ct.value for ct in ComponentType] else ComponentType.GENERIC),
                properties=comp_data.get('properties', {}),
                layout=comp_data.get('layout', {}),
                actions=[Action(**action) for action in comp_data.get('actions', [])],
                children=[build_component(child) for child in children_data]
            )

            # If this is a form and fields are missing, try to derive from children or prompt
            if component.type == ComponentType.FORM:
                fields = component.properties.get('fields', [])
                if not fields:
                    # Derive from child input components if present
                    child_inputs = [c for c in component.children if c.type == ComponentType.INPUT]
                    if child_inputs:
                        derived_fields = []
                        for child in child_inputs:
                            derived_fields.append({
                                'type': child.properties.get('type', 'text'),
                                'name': child.properties.get('name') or child.id or 'field',
                                'label': child.properties.get('label') or child.properties.get('name') or 'Field',
                                'placeholder': child.properties.get('placeholder', ''),
                                'required': child.properties.get('required', False),
                                'options': child.properties.get('options', [])
                            })
                        component.properties['fields'] = derived_fields
                    else:
                        # Fallback: infer common fields from the original prompt
                        inferred = self._infer_fields_from_prompt(original_prompt)
                        if inferred:
                            component.properties['fields'] = inferred

            return component

        components = [build_component(comp_data) for comp_data in data.get('components', [])]

        # If spec contains loose inputs/buttons at root for a form screen, group into a synthetic form
        if (data.get('screen_type') == 'form' or 'form' in original_prompt.lower()) and components:
            has_form = any(c.type == ComponentType.FORM for c in components)
            if not has_form:
                inputs = [c for c in components if c.type == ComponentType.INPUT]
                buttons = [c for c in components if c.type == ComponentType.BUTTON]
                others = [c for c in components if c.type not in (ComponentType.INPUT, ComponentType.BUTTON)]
                if inputs or buttons:
                    form_fields = [
                        {
                            'type': i.properties.get('type', 'text'),
                            'name': i.properties.get('name') or i.id,
                            'label': i.properties.get('label') or i.properties.get('name') or 'Field',
                            'placeholder': i.properties.get('placeholder', ''),
                            'required': i.properties.get('required', False)
                        } for i in inputs
                    ] or self._infer_fields_from_prompt(original_prompt)
                    submit_text = (buttons[0].properties.get('text')
                                   if buttons and buttons[0].properties.get('text') else 'Submit')
                    synthetic_form = UIComponent(
                        id='generated_form',
                        type=ComponentType.FORM,
                        properties={'title': data.get('title', 'Form'), 'fields': form_fields, 'submitText': submit_text},
                        layout={'width': '100%'},
                        actions=[],
                        children=[]
                    )
                    components = [synthetic_form] + others
        
        return ScreenSpecification(
            screen_type=ScreenType(data.get('screen_type', 'mixed')),
            title=data.get('title', 'Generated Screen'),
            description=data.get('description', original_prompt),
            theme=theme,
            components=components,
            layout=layout,
            metadata={'original_prompt': original_prompt}
        )

    def _fallback_ir_from_prompt(self, prompt: str, screen_type: str) -> Dict[str, Any]:
        p = prompt.lower()
        if 'catalog' in p or 'product' in p:
            return {
                'screen_type': 'mixed',
                'title': 'Product Catalog',
                'components': [
                    {
                        'id': 'product_grid',
                        'type': 'grid',
                        'properties': {
                            'columns': 3,
                            'items': [
                                {'title': 'Product 1', 'price': '$19.99', 'image': ''},
                                {'title': 'Product 2', 'price': '$29.99', 'image': ''},
                                {'title': 'Product 3', 'price': '$39.99', 'image': ''}
                            ]
                        },
                        'children': [
                            {
                                'id': 'product_card',
                                'type': 'card',
                                'properties': {'title': 'Title', 'content': 'Price', 'image': ''},
                                'children': []
                            }
                        ]
                    }
                ],
                'layout': {'type': 'grid', 'responsive': True, 'columns': 3, 'gap': '16px'}
            }
        if 'employee' in p and 'table' in p:
            return {
                'screen_type': 'table',
                'title': 'Employee Dashboard',
                'components': [
                    {
                        'id': 'employee_table',
                        'type': 'table',
                        'properties': {
                            'title': 'Employees',
                            'columns': ['name', 'role', 'salary'],
                            'searchable': True
                        }
                    }
                ],
                'layout': {'type': 'single-column', 'responsive': True, 'columns': 1, 'gap': '16px'}
            }
        # generic form fallback
        return {
            'screen_type': 'form',
            'title': 'Generated Form',
            'components': [
                {
                    'id': 'form', 'type': 'form',
                    'properties': {'title': 'Form', 'fields': self._infer_fields_from_prompt(prompt), 'submitText': 'Submit'}
                }
            ],
            'layout': {'type': 'single-column', 'responsive': True, 'columns': 1, 'gap': '16px'}
        }

    def _infer_fields_from_prompt(self, prompt: str) -> list:
        """Infer likely form fields (username, email, password, etc.) from the prompt text."""
        p = prompt.lower()
        inferred = []

        def add_field(name: str, ftype: str, label: str):
            inferred.append({
                'type': ftype,
                'name': name,
                'label': label,
                'placeholder': label,
                'required': True
            })

        if 'username' in p or 'user name' in p:
            add_field('username', 'text', 'Username')
        if 'email' in p:
            add_field('email', 'email', 'Email')
        if 'password' in p:
            add_field('password', 'password', 'Password')

        return inferred

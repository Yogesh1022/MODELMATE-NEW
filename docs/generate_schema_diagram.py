import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

def create_database_schema_diagram():
    """Generate a visual database schema diagram"""
    
    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    
    # Define collections and their relationships
    collections = {
        'users': {
            'pos': (2, 8),
            'fields': ['_id', 'email*', 'username*', 'password', 'role', 'profile', 'is_active'],
            'color': '#4CAF50'
        },
        'projects': {
            'pos': (8, 8),
            'fields': ['_id', 'title', 'focus_domain', 'projects[]', 'total_projects', 'created_at'],
            'color': '#2196F3'
        },
        'chat_responses': {
            'pos': (2, 5),
            'fields': ['_id', 'query*', 'response*', 'embedding[]', 'usage_count', 'created_at'],
            'color': '#FF9800'
        },
        'chat_history': {
            'pos': (5, 5),
            'fields': ['_id', 'user_id→users', 'session_id', 'conversation[]', 'created_at'],
            'color': '#9C27B0'
        },
        'project_embeddings': {
            'pos': (8, 5),
            'fields': ['_id', 'project_id', 'domain', 'embedding_vector[]', 'created_at'],
            'color': '#607D8B'
        },
        'research_papers': {
            'pos': (11, 5),
            'fields': ['_id', 'title*', 'abstract*', 'topic', 'authors[]', 'published_date'],
            'color': '#795548'
        },
        'paper_embeddings': {
            'pos': (11, 2),
            'fields': ['_id', 'paper_id→research_papers', 'topic', 'embedding_vector[]'],
            'color': '#E91E63'
        }
    }
    
    # Draw collections
    for collection_name, details in collections.items():
        x, y = details['pos']
        fields = details['fields']
        color = details['color']
        
        # Collection box
        box_width = 3.5
        box_height = 0.3 * len(fields) + 0.8
        
        rect = FancyBboxPatch(
            (x - box_width/2, y - box_height/2),
            box_width, box_height,
            boxstyle="round,pad=0.1",
            facecolor=color,
            edgecolor='black',
            alpha=0.7
        )
        ax.add_patch(rect)
        
        # Collection title
        ax.text(x, y + box_height/2 - 0.3, collection_name.upper(), 
                ha='center', va='center', fontsize=12, fontweight='bold', color='white')
        
        # Fields
        for i, field in enumerate(fields):
            field_y = y + box_height/2 - 0.7 - (i * 0.3)
            # Highlight indexed fields with *
            if '*' in field:
                field_color = 'yellow'
                field = field.replace('*', ' (indexed)')
            elif '→' in field:
                field_color = 'lightblue'
            else:
                field_color = 'white'
            
            ax.text(x, field_y, field, ha='center', va='center', 
                   fontsize=9, color=field_color, fontweight='bold' if '*' in field else 'normal')
    
    # Draw relationships
    relationships = [
        ('users', 'chat_history', 'user_id'),
        ('projects', 'project_embeddings', 'project_id'),
        ('research_papers', 'paper_embeddings', 'paper_id')
    ]
    
    for source, target, relationship in relationships:
        x1, y1 = collections[source]['pos']
        x2, y2 = collections[target]['pos']
        
        # Draw arrow
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                   arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0.1',
                                 color='red', lw=2))
        
        # Label relationship
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.2, relationship, ha='center', va='center',
               fontsize=8, color='red', fontweight='bold',
               bbox=dict(boxstyle="round,pad=0.2", facecolor='white', alpha=0.8))
    
    # Add title and legend
    ax.set_title('ModelMate Database Schema - MongoDB Collections', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Legend
    legend_elements = [
        patches.Patch(color='yellow', label='Indexed Fields'),
        patches.Patch(color='lightblue', label='Foreign Key References'),
        patches.Patch(color='red', label='Relationships')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    
    # Set limits and remove axes
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('docs/database_schema_diagram.png', dpi=300, bbox_inches='tight')
    plt.savefig('docs/database_schema_diagram.pdf', bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    create_database_schema_diagram()
    print("Database schema diagram generated successfully!")
    print("Files saved:")
    print("- docs/database_schema_diagram.png")
    print("- docs/database_schema_diagram.pdf")
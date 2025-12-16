from graphviz import Digraph

def draw_shif_architecture():
    dot = Digraph(comment="SHIF Intelligent Parsing Engine")
    dot.attr(rankdir='LR', fontsize='12')

    # Nodes
    dot.node('input', 'Incoming Message (SMS/USSD)', shape='box', style='filled', fillcolor='#E3F2FD')
    dot.node('pda', 'PDA-based Syntax Validator', shape='box', style='filled', fillcolor='#FFF9C4')
    dot.node('bert', 'BERT Semantic Intent Parser\n(Swahili/English fine-tuned)', shape='box', style='filled', fillcolor='#C8E6C9')
    dot.node('rewriter', 'Probabilistic Rewriter\n(spell-fix, reorder)', shape='box', style='filled', fillcolor='#FFECB3')
    dot.node('retry', 'Retry PDA', shape='ellipse', style='filled', fillcolor='#D1C4E9')
    dot.node('accept', 'Structured Output\n(Intent, Claim Type, etc.)', shape='box', style='filled', fillcolor='#A5D6A7')
    dot.node('log', 'Log for Manual Review', shape='box', style='filled', fillcolor='#EF9A9A')

    # Edges
    dot.edge('input', 'pda')
    dot.edge('pda', 'bert', label='Valid')
    dot.edge('pda', 'rewriter', label='Invalid')
    dot.edge('rewriter', 'retry')
    dot.edge('retry', 'pda', label='Recheck')
    dot.edge('bert', 'accept')
    dot.edge('retry', 'log', label='Still Invalid')

    # Render diagram
    dot.render('shif_architecture_diagram', format='png', cleanup=True)
    print("Diagram saved as 'shif_architecture_diagram.png'")

draw_shif_architecture()
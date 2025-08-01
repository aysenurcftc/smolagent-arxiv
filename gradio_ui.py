import gradio as gr

def create_interface(agent):
    """Create Gradio interface for the agent"""

    def chat_with_agent(message, history):
        """Chat function with the agent"""
        try:
            response = agent.run(message)
            return str(response)
        except Exception as e:
            return f"Error: {str(e)}"

    # Create Gradio ChatInterface
    interface = gr.ChatInterface(
        fn=chat_with_agent,
        title="📚 ArXiv Search",
        description="Search academic papers on ArXiv",
        theme=gr.themes.Soft(),
        css="footer {visibility: hidden}"
    )

    return interface

def launch_app(agent, share=True, inbrowser=True, port=7860):
    """Launch the Gradio application"""

    interface = create_interface(agent)
    interface.launch(
        share=share,
        inbrowser=inbrowser,
        server_port=port,
        show_error=True
    )

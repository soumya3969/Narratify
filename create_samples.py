"""
Script to create sample PDF files for testing.
Run this script to generate sample PDFs in the samples folder.
"""

import fitz  # PyMuPDF
import os


def create_simple_pdf(filepath: str, title: str, content: str):
    """Create a simple PDF with text content."""
    doc = fitz.open()
    
    # Split content into pages (rough estimate of page capacity)
    words = content.split()
    words_per_page = 250
    pages_content = []
    
    for i in range(0, len(words), words_per_page):
        page_text = " ".join(words[i:i + words_per_page])
        pages_content.append(page_text)
    
    if not pages_content:
        pages_content = [content]
    
    # Add title page
    title_page = doc.new_page()
    title_page.insert_text(
        (72, 200),
        title,
        fontsize=24,
        fontname="helv"
    )
    title_page.insert_text(
        (72, 250),
        "Sample PDF for Audiobook Converter",
        fontsize=12,
        fontname="helv"
    )
    
    # Add content pages
    for page_text in pages_content:
        page = doc.new_page()
        # Insert text with wrapping
        rect = fitz.Rect(72, 72, 540, 750)
        page.insert_textbox(rect, page_text, fontsize=11, fontname="helv")
    
    doc.save(filepath)
    doc.close()
    print(f"Created: {filepath}")


def main():
    # Ensure output directory exists
    samples_dir = os.path.join(os.path.dirname(__file__), "samples")
    os.makedirs(samples_dir, exist_ok=True)
    
    # Sample 1: Short story
    sample1_content = """
    The Journey Begins
    
    Once upon a time, in a small village nestled between rolling hills and a 
    sparkling river, there lived a young inventor named Maya. Maya had always 
    been fascinated by the way things worked. From the gears in the old clock 
    tower to the windmills that dotted the countryside, she spent her days 
    observing and learning.
    
    One morning, Maya woke up with an idea that would change everything. She 
    had dreamed of a machine that could turn written words into spoken ones, 
    allowing stories to come alive for those who could not read. With determination 
    in her heart, she gathered her tools and began to work.
    
    Days turned into weeks, and weeks into months. Maya faced many challenges 
    along the way. Some parts didn't fit together as she had imagined, and 
    other mechanisms failed repeatedly. But she never gave up. Each failure 
    taught her something new, and each lesson brought her closer to her goal.
    
    Finally, on a crisp autumn morning, Maya's invention was complete. She 
    placed a book beneath its sensors and pressed the activation button. The 
    machine hummed to life, and soon, a clear, melodious voice filled the room, 
    reading the first words of the story aloud.
    
    The villagers gathered to witness this marvel. Children who had never heard 
    stories read aloud listened with wonder in their eyes. Elderly folks who 
    could no longer see well enough to read smiled as beloved tales reached 
    their ears once more.
    
    Maya's invention spread far and wide, bringing the joy of stories to people 
    everywhere. And though she went on to create many more wonderful things, 
    she always remembered that first moment when words became voice, and voice 
    became connection.
    
    The End.
    """
    
    create_simple_pdf(
        os.path.join(samples_dir, "sample1.pdf"),
        "The Inventor's Dream",
        sample1_content
    )
    
    # Sample 2: Educational content (multi-page)
    sample2_content = """
    Introduction to Artificial Intelligence
    
    Chapter One: What is Artificial Intelligence?
    
    Artificial Intelligence, commonly known as AI, refers to the simulation of 
    human intelligence processes by computer systems. These processes include 
    learning, reasoning, and self-correction. AI has become one of the most 
    transformative technologies of our time, affecting virtually every industry 
    and aspect of our daily lives.
    
    The history of AI dates back to the 1950s when pioneers like Alan Turing 
    and John McCarthy laid the groundwork for what would become a revolutionary 
    field. Turing's famous question, "Can machines think?" sparked decades of 
    research and development that continues to this day.
    
    Chapter Two: Types of Artificial Intelligence
    
    AI can be broadly categorized into three types. First, we have Narrow AI, 
    also known as Weak AI, which is designed to perform specific tasks. Examples 
    include virtual assistants like Siri and Alexa, recommendation systems used 
    by Netflix and Amazon, and image recognition software.
    
    Second, there is General AI, sometimes called Strong AI, which would have 
    the ability to understand, learn, and apply intelligence to any problem, 
    much like a human being. This type of AI remains largely theoretical and 
    is a goal that researchers continue to work toward.
    
    Third, we have Super AI, a hypothetical form of artificial intelligence 
    that would surpass human intelligence in all aspects, including creativity, 
    problem-solving, and emotional intelligence. This concept is often explored 
    in science fiction but raises important ethical questions for the future.
    
    Chapter Three: Machine Learning
    
    Machine Learning is a subset of AI that focuses on the development of 
    algorithms that can learn from and make predictions based on data. Unlike 
    traditional programming, where rules are explicitly defined, machine learning 
    systems improve their performance through experience.
    
    There are three main types of machine learning. Supervised learning uses 
    labeled data to train models to make predictions. Unsupervised learning 
    finds patterns in unlabeled data. Reinforcement learning trains agents to 
    make sequences of decisions by rewarding desired behaviors.
    
    Chapter Four: Applications of AI
    
    AI has found applications across numerous fields. In healthcare, AI assists 
    in diagnosis, drug discovery, and personalized treatment plans. In finance, 
    it powers fraud detection, algorithmic trading, and risk assessment. In 
    transportation, AI enables autonomous vehicles and optimizes logistics.
    
    Education has also benefited from AI through personalized learning platforms 
    that adapt to individual student needs. Entertainment industries use AI for 
    content recommendation, game development, and special effects creation.
    
    Chapter Five: The Future of AI
    
    As AI continues to evolve, it presents both opportunities and challenges. 
    The technology has the potential to solve complex global problems, from 
    climate change to disease prevention. However, it also raises concerns 
    about job displacement, privacy, and the ethical use of automated systems.
    
    Researchers, policymakers, and industry leaders are working together to 
    ensure that AI development proceeds responsibly, with appropriate safeguards 
    and regulations in place. The goal is to harness the power of AI while 
    minimizing potential risks to society.
    
    Conclusion
    
    Artificial Intelligence represents one of the most significant technological 
    advances in human history. Understanding its capabilities, limitations, and 
    implications is essential for anyone living in the modern world. As we 
    continue to develop and deploy AI systems, thoughtful consideration of 
    their impact will help ensure that this powerful technology benefits all 
    of humanity.
    """
    
    create_simple_pdf(
        os.path.join(samples_dir, "sample2.pdf"),
        "Introduction to AI",
        sample2_content
    )
    
    print("\nSample PDFs created successfully!")


if __name__ == "__main__":
    main()

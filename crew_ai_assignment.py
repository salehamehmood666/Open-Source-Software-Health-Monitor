"""
CrewAI Agentic Assignment
This script demonstrates how to create and orchestrate AI agents using CrewAI framework.
"""

from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize the language model with Google Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-pro",
    temperature=0.7,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


# Define Agents
researcher = Agent(
    role="Research Analyst",
    goal="Conduct thorough research on given topics and provide detailed insights",
    backstory="""You are an experienced research analyst with a keen eye for detail.
    You excel at gathering information from various sources and synthesizing it into
    comprehensive reports. Your analytical skills help identify trends and patterns.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

writer = Agent(
    role="Content Writer",
    goal="Create engaging and well-structured content based on research findings",
    backstory="""You are a talented content writer with years of experience in
    creating compelling narratives. You have a gift for transforming complex information
    into easy-to-understand content that resonates with the target audience.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

editor = Agent(
    role="Senior Editor",
    goal="Review and refine content to ensure quality and accuracy",
    backstory="""You are a meticulous senior editor with a sharp eye for detail.
    You ensure that all content meets the highest standards of quality, accuracy,
    and readability. Your expertise helps polish content to perfection.""",
    verbose=True,
    allow_delegation=True,
    llm=llm
)


# Define Tasks
research_task = Task(
    description="""Research the latest trends in artificial intelligence and machine learning
    for 2025. Focus on:
    1. Emerging AI technologies
    2. Industry applications
    3. Future predictions
    4. Key challenges and opportunities
    
    Provide a comprehensive analysis with credible insights.""",
    agent=researcher,
    expected_output="A detailed research report covering all specified aspects of AI and ML trends"
)

writing_task = Task(
    description="""Using the research findings, create an engaging article about
    AI and ML trends in 2025. The article should be:
    - Well-structured with clear sections
    - Easy to understand for a general audience
    - Approximately 800-1000 words
    - Include actionable insights
    
    Make it informative yet accessible.""",
    agent=writer,
    expected_output="A well-written article of 800-1000 words about AI and ML trends"
)

editing_task = Task(
    description="""Review the article and:
    1. Check for grammatical errors and typos
    2. Ensure logical flow and coherence
    3. Verify accuracy of information
    4. Improve readability where needed
    5. Provide final polished version
    
    Deliver a publication-ready article.""",
    agent=editor,
    expected_output="A polished, publication-ready article with all corrections and improvements"
)


# Create the Crew
content_crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,  # Tasks will be executed sequentially
    verbose=True
)


def main():
    """
    Main function to execute the CrewAI workflow
    """
    print("=" * 80)
    print("Starting CrewAI Agentic Assignment")
    print("=" * 80)
    print("\n")
    
    try:
        # Execute the crew
        result = content_crew.kickoff()
        
        print("\n")
        print("=" * 80)
        print("FINAL RESULT")
        print("=" * 80)
        print("\n")
        print(result)
        
        # Save the result to a file
        with open("crew_output.txt", "w", encoding="utf-8") as f:
            f.write(str(result))
        
        print("\n")
        print("Result saved to 'crew_output.txt'")
        
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        print("\nPlease ensure:")
        print("1. CrewAI is installed: pip install crewai")
        print("2. LangChain OpenAI is installed: pip install langchain-openai")
        print("3. OPENAI_API_KEY is set in your environment variables")


if __name__ == "__main__":
    main()


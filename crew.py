import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool,
	FileReadTool,
	DOCXSearchTool
)





@CrewBase
class AiBlogGeneratorCrew:
    """AiBlogGenerator crew"""

    
    @agent
    def information_research_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["information_research_specialist"],
            
            
            tools=[				SerperDevTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def content_writer(self) -> Agent:
        
        embedding_config_docxsearchtool = dict(
            llm=dict(
                provider="openai",
                config=dict(
                    model="gpt-4o",
                ),
            ),
            embedder=dict(
                provider="openai",
                config=dict(
                    model="gpt-4o",
                ),
            ),
        )
        
        return Agent(
            config=self.agents_config["content_writer"],
            
            
            tools=[				DOCXSearchTool(config=embedding_config_docxsearchtool)],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def content_editor(self) -> Agent:
        
        return Agent(
            config=self.agents_config["content_editor"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    

    
    @task
    def research_topic_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["research_topic_analysis"],
            markdown=False,
            
            
        )
    
    @task
    def write_blog_post(self) -> Task:
        return Task(
            config=self.tasks_config["write_blog_post"],
            markdown=False,
            
            
        )
    
    @task
    def edit_and_polish_blog_post(self) -> Task:
        return Task(
            config=self.tasks_config["edit_and_polish_blog_post"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the AiBlogGenerator crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,


            manager_llm=LLM(model="openai/gpt-4o-mini"),


            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )



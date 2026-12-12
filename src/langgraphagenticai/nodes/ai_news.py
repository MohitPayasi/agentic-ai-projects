from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate

class AI_NEWS_NODE:
    def __init__(self,llm):
        self.tavily = TavilyClient()
        self.llm=llm
        # this  is used to capture various step in this file so that later an used in UI bbe 
        self.state={}
    
    def fetch_news(self,state:dict)-> dict:
        """ Based on specified  frequency fetch news"""

        frequency=state['messages'][0].content.lower()
        self.state['frequency']=frequency
        time_range_map={'daily':'d','weekly':'w','monthly':'m','yearly':'y'}
        days_map={'daily':1,'weekly':7,'monthly':30,'yearly':365}
         
        responce= self.tavily.search(query='top ai news india and globally',
        topic='news',time_range=time_range_map[frequency],
        include_answer='advanced',
        max_results=15,
        days=days_map[frequency])
        state['news_data']=responce.get('results',[])
        self.state['news_data']=state['news_data']
        return state


    def summarise_news(self,state:dict)->dict:
        """Summarize the fetched news using an LLM"""
        
        news_items=self.state['news_data']
        prompt_template = ChatPromptTemplate.from_messages([
    ("system", """Summarize AI news articles into markdown format. For each item include:
    - Date in **YYYY-MM-DD** format in IST timezone
    - Concise sentences summary from latest news
    - Sort news by date wise (latest first)
    - Source URL as link

    Use format:
    ### [Date]
    - [Summary](URL)"""),
    ("user", "Articles:\n{articles}")])

        articles_str = "\n\n".join([
            f"Content: {item.get('content', '')}\nURL: {item.get('url', '')}\nDate: {item.get('published_date', '')}"
            for item in news_items])
        response = self.llm.invoke(
    prompt_template.format(articles=articles_str)
)

        state['summary'] = response.content

        self.state['summary'] = state['summary']

        return self.state    


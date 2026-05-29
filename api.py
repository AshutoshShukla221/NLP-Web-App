from groq import Groq

client=Groq(
  api_key="GROQ_API_KEY"
  )

class API:
  def sentiment_analysis(self,text):
    self.prompt=f"""
    Find the Sentiment of the following text
    Text={text}
    
    Return only:
    Positive
    Negative
    Neutral
    """
    return self.op(self.prompt)




  def abuse_detection(self,text):

    self.prompt = f"""
    Check whether the following text contains abusive language.

    Text: {text}

    Return only:
    Abusive
    Not Abusive
    """
    return self.op(self.prompt)

  def ner(self,text):
    self.prompt=f""" 
      Extract all named entities from the following text
      Text={text}
      Return ONLY valid JSON.

       Example:

     {{
        "PERSON": [],
        "ORGANIZATION": [],
        "LOCATION": [],
        "DATE": []
      }}
         """
    return self.op(self.prompt)




  def op(self,prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return response.choices[0].message.content
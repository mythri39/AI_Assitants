from openai import OpenAI
import os
import numpy
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
      base_url = os.getenv("BASE_URL"),
      api_key = os.getenv("API_KEY"),

)
def get_embedding(text):

  response = client.embeddings.create(
    model = os.getenv("EMBED_MODEL"),
    input = text,
)
  return response.data[0].embedding
def cosine_similarity(A,B):
   dotproduct = numpy.dot(A, B)
   lenA = numpy.linalg.norm(A)
   lenB = numpy.linalg.norm(B)
   return dotproduct/(lenA*lenB)
text1 = "Python is a Programming langugage"
text2 = "Python is good for beginners"
embedding1 = get_embedding(text1)
embedding2 = get_embedding(text2)
similarity12= cosine_similarity(embedding1,embedding2)
print(similarity12)
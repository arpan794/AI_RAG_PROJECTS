from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain.text_splitter import RecursiveCharacterTextSplitter

def ingest_video(video_id):
    try:
        transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=['en'])
        transcript = " ".join(chunk.text for chunk in transcript_list)
        
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        
        chunks = splitter.create_documents(
            [transcript],
            metadatas=[{"source": video_id}]
        )
        
        return chunks
    
    except TranscriptsDisabled:
        print("No caption available for this video")
        return None
      
"""
Day 1 - Exercise 2: Simple Voice Loop (Batch Processing)

This script implements a basic turn-based voice interaction system:
1. Record user speech
2. Transcribe with Whisper (simulated for now)
3. Generate response with LLM (simulated for now)
4. Convert to speech with TTS (simulated for now)
5. Play back to user

This is a BATCH/TURN-BASED system - we wait for complete utterances.
"""

import sounddevice as sd
import numpy as np
import time
from datetime import datetime
import os


class SimpleVoiceAgent:
    """A simple batch-processing voice agent."""
    
    def __init__(self, sample_rate=16000, record_duration=5):
        self.sample_rate = sample_rate
        self.record_duration = record_duration
        self.conversation_history = []
        
    def record_audio(self):
        """Record audio from microphone."""
        print("\n🎤 Listening... (speak now)")
        print(f"   Recording for {self.record_duration} seconds...")
        
        try:
            audio_data = sd.rec(
                int(self.record_duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype='int16'
            )
            sd.wait()
            
            # Check if audio was captured
            audio_float = audio_data.astype(np.float32) / 32768.0
            max_amplitude = np.max(np.abs(audio_float))
            
            if max_amplitude < 0.01:
                print("   ⚠️  Very quiet audio detected")
                return None
            
            print("   ✅ Audio captured")
            return audio_data
            
        except Exception as e:
            print(f"   ❌ Recording failed: {e}")
            return None
    
    def transcribe_audio(self, audio_data):
        """
        Transcribe audio to text using ASR.
        
        In a real implementation, this would use Whisper or another ASR model.
        For now, we simulate it with a delay and mock response.
        """
        if audio_data is None:
            return None
        
        print("\n🔄 Transcribing...")
        
        # Simulate ASR processing time (200-500ms typical)
        time.sleep(0.3)
        
        # In Day 2, we'll replace this with actual Whisper transcription
        # For now, we'll simulate based on audio characteristics
        audio_float = audio_data.astype(np.float32) / 32768.0
        rms = np.sqrt(np.mean(audio_float**2))
        
        # Mock transcription based on audio energy
        if rms > 0.05:
            transcript = "Hello, how can you help me today?"
        elif rms > 0.02:
            transcript = "What's the weather like?"
        else:
            transcript = "I need some information."
        
        print(f"   📝 Transcript: \"{transcript}\"")
        return transcript
    
    def generate_response(self, transcript):
        """
        Generate response using LLM.
        
        In a real implementation, this would use GPT, Claude, or another LLM.
        For now, we simulate it with a delay and mock response.
        """
        if not transcript:
            return None
        
        print("\n🤔 Thinking...")
        
        # Simulate LLM processing time (500-2000ms typical)
        time.sleep(0.8)
        
        # Mock responses based on keywords
        transcript_lower = transcript.lower()
        
        if "hello" in transcript_lower or "hi" in transcript_lower:
            response = "Hello! I'm your voice assistant. How can I help you today?"
        elif "weather" in transcript_lower:
            response = "I'd be happy to check the weather for you. What location are you interested in?"
        elif "help" in transcript_lower:
            response = "I can assist you with various tasks. What would you like to know?"
        else:
            response = "I understand. Could you tell me more about what you need?"
        
        print(f"   💭 Response: \"{response}\"")
        return response
    
    def synthesize_speech(self, text):
        """
        Convert text to speech using TTS.
        
        In a real implementation, this would use Piper, Coqui, or another TTS.
        For now, we simulate it with a delay and beep.
        """
        if not text:
            return None
        
        print("\n🔊 Generating speech...")
        
        # Simulate TTS processing time (200-1000ms typical)
        time.sleep(0.5)
        
        # Generate a simple beep as placeholder
        # In Day 3, we'll replace this with actual TTS
        duration = 0.5  # seconds
        frequency = 440  # Hz (A4 note)
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        audio = np.sin(2 * np.pi * frequency * t) * 0.3
        audio = (audio * 32767).astype(np.int16)
        
        print("   ✅ Speech generated (placeholder beep)")
        return audio
    
    def play_audio(self, audio_data):
        """Play audio through speakers."""
        if audio_data is None:
            return
        
        print("\n🔊 Speaking...")
        
        try:
            sd.play(audio_data, self.sample_rate)
            sd.wait()
            print("   ✅ Playback complete")
            
        except Exception as e:
            print(f"   ❌ Playback failed: {e}")
    
    def process_turn(self):
        """Process one complete turn of conversation."""
        print("\n" + "="*60)
        print(f"TURN {len(self.conversation_history) + 1}")
        print("="*60)
        
        start_time = time.time()
        
        # Step 1: Record audio
        audio_data = self.record_audio()
        if audio_data is None:
            print("\n❌ No audio captured. Please try again.")
            return False
        
        record_time = time.time()
        
        # Step 2: Transcribe
        transcript = self.transcribe_audio(audio_data)
        if not transcript:
            print("\n❌ Transcription failed.")
            return False
        
        transcribe_time = time.time()
        
        # Step 3: Generate response
        response = self.generate_response(transcript)
        if not response:
            print("\n❌ Response generation failed.")
            return False
        
        llm_time = time.time()
        
        # Step 4: Synthesize speech
        response_audio = self.synthesize_speech(response)
        
        tts_time = time.time()
        
        # Step 5: Play response
        self.play_audio(response_audio)
        
        end_time = time.time()
        
        # Save to conversation history
        self.conversation_history.append({
            'user': transcript,
            'assistant': response,
            'timestamp': datetime.now().isoformat()
        })
        
        # Display timing breakdown
        print("\n⏱️  TIMING BREAKDOWN:")
        print(f"   Recording:      {record_time - start_time:.2f}s")
        print(f"   Transcription:  {transcribe_time - record_time:.2f}s")
        print(f"   LLM Response:   {llm_time - transcribe_time:.2f}s")
        print(f"   TTS Generation: {tts_time - llm_time:.2f}s")
        print(f"   Playback:       {end_time - tts_time:.2f}s")
        print(f"   TOTAL:          {end_time - start_time:.2f}s")
        
        return True
    
    def run(self, max_turns=None):
        """Run the voice agent for multiple turns."""
        print("\n" + "="*60)
        print("SIMPLE VOICE AGENT - BATCH MODE")
        print("="*60)
        print("\nThis is a turn-based voice agent that:")
        print("1. Records your speech (5 seconds)")
        print("2. Transcribes it (simulated)")
        print("3. Generates a response (simulated)")
        print("4. Speaks back (placeholder beep)")
        print("\nNote: ASR, LLM, and TTS are simulated for now.")
        print("We'll implement real versions in Days 2-4.")
        print("="*60)
        
        turn_count = 0
        
        while True:
            if max_turns and turn_count >= max_turns:
                break
            
            input("\nPress Enter to start speaking (or Ctrl+C to exit)...")
            
            success = self.process_turn()
            
            if success:
                turn_count += 1
            
            # Ask if user wants to continue
            if max_turns is None:
                continue_choice = input("\nContinue? (y/n): ").strip().lower()
                if continue_choice != 'y':
                    break
        
        # Display conversation summary
        self.display_summary()
    
    def display_summary(self):
        """Display conversation summary."""
        print("\n" + "="*60)
        print("CONVERSATION SUMMARY")
        print("="*60)
        
        if not self.conversation_history:
            print("No conversations recorded.")
        else:
            for i, turn in enumerate(self.conversation_history, 1):
                print(f"\nTurn {i}:")
                print(f"  User: {turn['user']}")
                print(f"  Assistant: {turn['assistant']}")
        
        print("\n" + "="*60)
        print(f"Total turns: {len(self.conversation_history)}")
        print("="*60 + "\n")


def main():
    """Main function to run the voice agent."""
    import sys
    
    # Parse command line arguments
    record_duration = 5
    max_turns = None
    
    if len(sys.argv) > 1:
        try:
            record_duration = int(sys.argv[1])
        except ValueError:
            print("Usage: python 02_simple_voice_loop.py [record_duration] [max_turns]")
            return
    
    if len(sys.argv) > 2:
        try:
            max_turns = int(sys.argv[2])
        except ValueError:
            print("Usage: python 02_simple_voice_loop.py [record_duration] [max_turns]")
            return
    
    # Create and run agent
    agent = SimpleVoiceAgent(record_duration=record_duration)
    
    try:
        agent.run(max_turns=max_turns)
    except KeyboardInterrupt:
        print("\n\n👋 Agent stopped by user.")
        agent.display_summary()


if __name__ == "__main__":
    main()

# Made with Bob

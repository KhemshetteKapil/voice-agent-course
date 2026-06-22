"""
Day 1 - Bonus Exercise: VAD + ASR Demo

This script demonstrates Voice Activity Detection (VAD) and 
Automatic Speech Recognition (ASR) working together.

Note: This uses simulated ASR for Day 1. Real Whisper implementation 
will be in Day 2.
"""

import numpy as np
import sounddevice as sd
import time
from datetime import datetime


class SimpleVAD:
    """
    Simple Voice Activity Detection using energy-based method.
    
    This detects when someone is speaking vs silence/noise.
    """
    
    def __init__(self, threshold=0.02, sample_rate=16000):
        """
        Initialize VAD.
        
        Args:
            threshold: Energy threshold (0.0 to 1.0)
                      Lower = more sensitive
                      Higher = less sensitive
            sample_rate: Audio sample rate in Hz
        """
        self.threshold = threshold
        self.sample_rate = sample_rate
        print(f"✅ VAD initialized (threshold={threshold})")
    
    def calculate_energy(self, audio_data):
        """Calculate RMS (Root Mean Square) energy of audio."""
        audio_float = audio_data.astype(np.float32) / 32768.0
        rms = np.sqrt(np.mean(audio_float ** 2))
        return rms
    
    def is_speech(self, audio_data):
        """
        Detect if audio contains speech.
        
        Args:
            audio_data: Audio samples as numpy array
            
        Returns:
            True if speech detected, False if silence
        """
        energy = self.calculate_energy(audio_data)
        is_speech = energy > self.threshold
        
        return is_speech, energy
    
    def find_speech_segments(self, audio_data, window_size=0.5):
        """
        Find all speech segments in audio.
        
        Args:
            audio_data: Full audio recording
            window_size: Size of analysis window in seconds
            
        Returns:
            List of (start_time, end_time, energy) tuples
        """
        window_samples = int(window_size * self.sample_rate)
        segments = []
        in_speech = False
        start_time = 0
        
        for i in range(0, len(audio_data), window_samples):
            window = audio_data[i:i+window_samples]
            
            if len(window) < window_samples:
                break
            
            is_speech, energy = self.is_speech(window)
            current_time = i / self.sample_rate
            
            if is_speech:
                if not in_speech:
                    start_time = current_time
                    in_speech = True
            else:
                if in_speech:
                    end_time = current_time
                    segments.append((start_time, end_time, energy))
                    in_speech = False
        
        # Handle case where speech continues to end
        if in_speech:
            end_time = len(audio_data) / self.sample_rate
            segments.append((start_time, end_time, energy))
        
        return segments


class SimulatedASR:
    """
    Simulated Automatic Speech Recognition.
    
    In Day 2, this will be replaced with real Whisper ASR.
    For now, it simulates transcription based on audio characteristics.
    """
    
    def __init__(self, model_name="base"):
        """
        Initialize ASR.
        
        Args:
            model_name: Model size (tiny, base, small, medium, large)
        """
        self.model_name = model_name
        self.processing_times = {
            'tiny': 0.1,
            'base': 0.3,
            'small': 0.5,
            'medium': 1.0,
            'large': 2.0
        }
        print(f"✅ ASR initialized (model={model_name})")
    
    def transcribe(self, audio_data, language=None):
        """
        Transcribe audio to text.
        
        Args:
            audio_data: Audio samples as numpy array
            language: Language code (e.g., 'en', 'es')
            
        Returns:
            Transcribed text
        """
        # Simulate processing time
        processing_time = self.processing_times.get(self.model_name, 0.3)
        time.sleep(processing_time)
        
        # Calculate audio characteristics
        audio_float = audio_data.astype(np.float32) / 32768.0
        rms = np.sqrt(np.mean(audio_float ** 2))
        duration = len(audio_data) / 16000
        
        # Simulate transcription based on audio energy
        # In Day 2, this will be real Whisper transcription
        if rms > 0.1:
            transcript = "Hello, this is a test of the voice recognition system."
        elif rms > 0.05:
            transcript = "Can you hear me clearly?"
        elif rms > 0.02:
            transcript = "Testing one two three."
        else:
            transcript = "[inaudible]"
        
        return {
            'text': transcript,
            'duration': duration,
            'confidence': min(rms * 10, 1.0),
            'language': language or 'en'
        }


class VADASRPipeline:
    """
    Complete VAD + ASR pipeline.
    
    This is how real voice agents work:
    1. VAD detects speech
    2. If speech detected, ASR transcribes it
    3. Return transcription
    """
    
    def __init__(self, vad_threshold=0.02, asr_model="base"):
        """
        Initialize the pipeline.
        
        Args:
            vad_threshold: VAD sensitivity threshold
            asr_model: ASR model size
        """
        self.vad = SimpleVAD(threshold=vad_threshold)
        self.asr = SimulatedASR(model_name=asr_model)
        self.sample_rate = 16000
        
        print("\n" + "="*60)
        print("VAD + ASR PIPELINE INITIALIZED")
        print("="*60)
    
    def process_audio(self, audio_data, verbose=True):
        """
        Process audio through VAD + ASR pipeline.
        
        Args:
            audio_data: Audio samples
            verbose: Print detailed information
            
        Returns:
            Dictionary with results
        """
        start_time = time.time()
        
        # Step 1: VAD - Check if speech is present
        if verbose:
            print("\n🔍 Step 1: Voice Activity Detection...")
        
        is_speech, energy = self.vad.is_speech(audio_data)
        vad_time = time.time() - start_time
        
        if verbose:
            print(f"   Energy: {energy:.4f}")
            print(f"   Threshold: {self.vad.threshold}")
            print(f"   Result: {'✅ SPEECH' if is_speech else '❌ SILENCE'}")
            print(f"   Time: {vad_time*1000:.1f}ms")
        
        # If no speech, return early (save ASR processing)
        if not is_speech:
            return {
                'has_speech': False,
                'transcript': None,
                'energy': energy,
                'vad_time': vad_time,
                'asr_time': 0,
                'total_time': vad_time
            }
        
        # Step 2: ASR - Transcribe the speech
        if verbose:
            print("\n📝 Step 2: Automatic Speech Recognition...")
        
        asr_start = time.time()
        result = self.asr.transcribe(audio_data)
        asr_time = time.time() - asr_start
        
        if verbose:
            print(f"   Transcript: \"{result['text']}\"")
            print(f"   Confidence: {result['confidence']:.2f}")
            print(f"   Duration: {result['duration']:.2f}s")
            print(f"   Time: {asr_time*1000:.1f}ms")
        
        total_time = time.time() - start_time
        
        return {
            'has_speech': True,
            'transcript': result['text'],
            'confidence': result['confidence'],
            'energy': energy,
            'vad_time': vad_time,
            'asr_time': asr_time,
            'total_time': total_time
        }
    
    def record_and_process(self, duration=5.0):
        """
        Record audio and process through pipeline.
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            Processing results
        """
        print("\n" + "="*60)
        print(f"🎤 RECORDING FOR {duration} SECONDS")
        print("="*60)
        print("Speak now...")
        
        # Record audio
        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()
        
        print("✅ Recording complete!")
        
        # Process through pipeline
        result = self.process_audio(audio, verbose=True)
        
        # Display summary
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        
        if result['has_speech']:
            print(f"✅ Speech detected and transcribed")
            print(f"📝 Transcript: \"{result['transcript']}\"")
            print(f"⏱️  Total time: {result['total_time']*1000:.1f}ms")
            print(f"   - VAD: {result['vad_time']*1000:.1f}ms")
            print(f"   - ASR: {result['asr_time']*1000:.1f}ms")
        else:
            print(f"❌ No speech detected (silence or noise)")
            print(f"⏱️  VAD time: {result['vad_time']*1000:.1f}ms")
            print(f"💡 ASR was skipped (saved processing time!)")
        
        print("="*60 + "\n")
        
        return result
    
    def analyze_recording(self, duration=10.0):
        """
        Record and analyze speech segments.
        
        Args:
            duration: Recording duration in seconds
        """
        print("\n" + "="*60)
        print(f"🎤 RECORDING FOR {duration} SECONDS")
        print("="*60)
        print("Try speaking at different times with pauses...")
        
        # Record audio
        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()
        
        print("✅ Recording complete! Analyzing...")
        
        # Find speech segments
        segments = self.vad.find_speech_segments(audio, window_size=0.5)
        
        print("\n" + "="*60)
        print("SPEECH SEGMENTS DETECTED")
        print("="*60)
        
        if not segments:
            print("❌ No speech segments found")
        else:
            print(f"✅ Found {len(segments)} speech segment(s):\n")
            
            for i, (start, end, energy) in enumerate(segments, 1):
                duration = end - start
                print(f"Segment {i}:")
                print(f"  Time: {start:.2f}s - {end:.2f}s ({duration:.2f}s)")
                print(f"  Energy: {energy:.4f}")
                
                # Extract and transcribe this segment
                start_sample = int(start * self.sample_rate)
                end_sample = int(end * self.sample_rate)
                segment_audio = audio[start_sample:end_sample]
                
                result = self.asr.transcribe(segment_audio)
                print(f"  Transcript: \"{result['text']}\"")
                print()
        
        print("="*60 + "\n")


def demo_vad_only():
    """Demo: VAD only (no ASR)"""
    print("\n" + "="*60)
    print("DEMO 1: VAD ONLY")
    print("="*60)
    print("\nThis demo shows how VAD detects speech vs silence.")
    
    vad = SimpleVAD(threshold=0.02)
    
    input("\nPress Enter to record 3 seconds (try speaking)...")
    
    audio = sd.rec(int(3 * 16000), samplerate=16000, channels=1, dtype='int16')
    sd.wait()
    
    is_speech, energy = vad.is_speech(audio)
    
    print(f"\n📊 Results:")
    print(f"   Energy level: {energy:.4f}")
    print(f"   Threshold: {vad.threshold}")
    print(f"   Detection: {'✅ SPEECH' if is_speech else '❌ SILENCE'}")


def demo_asr_only():
    """Demo: ASR only (no VAD)"""
    print("\n" + "="*60)
    print("DEMO 2: ASR ONLY")
    print("="*60)
    print("\nThis demo shows ASR transcription (simulated).")
    
    asr = SimulatedASR(model_name="base")
    
    input("\nPress Enter to record 5 seconds...")
    
    audio = sd.rec(int(5 * 16000), samplerate=16000, channels=1, dtype='int16')
    sd.wait()
    
    print("\n🔄 Transcribing...")
    result = asr.transcribe(audio)
    
    print(f"\n📝 Results:")
    print(f"   Transcript: \"{result['text']}\"")
    print(f"   Confidence: {result['confidence']:.2f}")
    print(f"   Duration: {result['duration']:.2f}s")


def demo_vad_asr_pipeline():
    """Demo: Complete VAD + ASR pipeline"""
    print("\n" + "="*60)
    print("DEMO 3: VAD + ASR PIPELINE")
    print("="*60)
    print("\nThis demo shows the complete pipeline:")
    print("1. VAD detects if there's speech")
    print("2. If yes, ASR transcribes it")
    print("3. If no, ASR is skipped (saves time!)")
    
    pipeline = VADASRPipeline(vad_threshold=0.02, asr_model="base")
    
    input("\nPress Enter to start...")
    
    # Test 1: With speech
    print("\n--- Test 1: Speak normally ---")
    pipeline.record_and_process(duration=5.0)
    
    # Test 2: Silence
    input("\nPress Enter for Test 2 (try staying silent)...")
    print("\n--- Test 2: Stay silent ---")
    pipeline.record_and_process(duration=3.0)


def demo_segment_analysis():
    """Demo: Analyze speech segments"""
    print("\n" + "="*60)
    print("DEMO 4: SPEECH SEGMENT ANALYSIS")
    print("="*60)
    print("\nThis demo finds all speech segments in a recording.")
    print("Try speaking multiple times with pauses in between.")
    
    pipeline = VADASRPipeline(vad_threshold=0.02, asr_model="base")
    
    input("\nPress Enter to start 10-second recording...")
    
    pipeline.analyze_recording(duration=10.0)


def main():
    """Main demo menu"""
    while True:
        print("\n" + "="*60)
        print("VAD + ASR DEMONSTRATION")
        print("="*60)
        print("\nChoose a demo:")
        print("1. VAD Only - Detect speech vs silence")
        print("2. ASR Only - Transcribe audio")
        print("3. VAD + ASR Pipeline - Complete system")
        print("4. Segment Analysis - Find all speech segments")
        print("5. Exit")
        print("="*60)
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == "1":
            demo_vad_only()
        elif choice == "2":
            demo_asr_only()
        elif choice == "3":
            demo_vad_asr_pipeline()
        elif choice == "4":
            demo_segment_analysis()
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    print("\n🎙️  VAD + ASR Demo")
    print("Day 1 - Bonus Exercise\n")
    
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure your microphone is connected and working!")

# Made with Bob

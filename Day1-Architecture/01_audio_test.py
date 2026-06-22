"""
Day 1 - Exercise 1: Audio Recording and Playback Test

This script tests your audio setup by:
1. Recording audio from your microphone
2. Playing it back through your speakers
3. Saving it to a file for inspection

This ensures your hardware is working before building the voice agent.
"""

import sounddevice as sd
import soundfile as sf
import numpy as np
from datetime import datetime
import os

# Audio configuration
SAMPLE_RATE = 16000  # 16kHz is standard for speech
CHANNELS = 1  # Mono audio
DURATION = 5  # Record for 5 seconds
DTYPE = 'int16'  # 16-bit audio


def list_audio_devices():
    """List all available audio input and output devices."""
    print("\n" + "="*60)
    print("AVAILABLE AUDIO DEVICES")
    print("="*60)
    devices = sd.query_devices()
    print(devices)
    print("="*60 + "\n")


def test_recording():
    """Record audio from the microphone."""
    print("\n🎤 RECORDING TEST")
    print("-" * 60)
    print(f"Recording for {DURATION} seconds...")
    print("Speak into your microphone now!")
    print("-" * 60)
    
    try:
        # Record audio
        audio_data = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype=DTYPE
        )
        sd.wait()  # Wait until recording is finished
        
        print("✅ Recording complete!")
        
        # Calculate some basic statistics
        audio_float = audio_data.astype(np.float32) / 32768.0  # Normalize to [-1, 1]
        max_amplitude = np.max(np.abs(audio_float))
        rms = np.sqrt(np.mean(audio_float**2))
        
        print(f"\n📊 Audio Statistics:")
        print(f"   Duration: {DURATION} seconds")
        print(f"   Sample Rate: {SAMPLE_RATE} Hz")
        print(f"   Channels: {CHANNELS}")
        print(f"   Max Amplitude: {max_amplitude:.3f}")
        print(f"   RMS Level: {rms:.3f}")
        
        if max_amplitude < 0.01:
            print("\n⚠️  WARNING: Very low audio level detected!")
            print("   Check your microphone volume settings.")
        elif max_amplitude > 0.95:
            print("\n⚠️  WARNING: Audio may be clipping!")
            print("   Reduce your microphone volume.")
        else:
            print("\n✅ Audio levels look good!")
        
        return audio_data
        
    except Exception as e:
        print(f"\n❌ Recording failed: {e}")
        print("   Check that your microphone is connected and permissions are granted.")
        return None


def test_playback(audio_data):
    """Play back the recorded audio."""
    if audio_data is None:
        print("\n❌ No audio data to play back.")
        return
    
    print("\n🔊 PLAYBACK TEST")
    print("-" * 60)
    print("Playing back your recording...")
    print("-" * 60)
    
    try:
        sd.play(audio_data, SAMPLE_RATE)
        sd.wait()  # Wait until playback is finished
        print("✅ Playback complete!")
        
    except Exception as e:
        print(f"\n❌ Playback failed: {e}")
        print("   Check that your speakers/headphones are connected.")


def save_audio(audio_data):
    """Save the recorded audio to a file."""
    if audio_data is None:
        print("\n❌ No audio data to save.")
        return
    
    # Create recordings directory if it doesn't exist
    os.makedirs("recordings", exist_ok=True)
    
    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"recordings/test_recording_{timestamp}.wav"
    
    try:
        sf.write(filename, audio_data, SAMPLE_RATE)
        print(f"\n💾 Audio saved to: {filename}")
        print(f"   File size: {os.path.getsize(filename)} bytes")
        
    except Exception as e:
        print(f"\n❌ Failed to save audio: {e}")


def run_full_test():
    """Run the complete audio test suite."""
    print("\n" + "="*60)
    print("AUDIO SYSTEM TEST")
    print("="*60)
    print("\nThis test will:")
    print("1. List your audio devices")
    print("2. Record 5 seconds of audio from your microphone")
    print("3. Play it back through your speakers")
    print("4. Save it to a file")
    print("\nMake sure your microphone and speakers are connected!")
    print("="*60)
    
    input("\nPress Enter to start the test...")
    
    # Step 1: List devices
    list_audio_devices()
    
    # Step 2: Record audio
    audio_data = test_recording()
    
    if audio_data is not None:
        # Step 3: Play back
        input("\nPress Enter to play back the recording...")
        test_playback(audio_data)
        
        # Step 4: Save to file
        save_audio(audio_data)
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60)
    print("\n✅ If you heard your voice played back, your audio setup is working!")
    print("✅ You're ready to build voice agents!")
    print("\n💡 Tip: Check the 'recordings' folder to see your saved audio file.")
    print("="*60 + "\n")


def interactive_mode():
    """Interactive mode for testing different configurations."""
    while True:
        print("\n" + "="*60)
        print("AUDIO TEST - INTERACTIVE MODE")
        print("="*60)
        print("\nOptions:")
        print("1. List audio devices")
        print("2. Record and playback (5 seconds)")
        print("3. Record and playback (custom duration)")
        print("4. Run full test suite")
        print("5. Exit")
        print("="*60)
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            list_audio_devices()
        elif choice == "2":
            audio = test_recording()
            if audio is not None:
                test_playback(audio)
        elif choice == "3":
            try:
                duration = int(input("Enter duration in seconds: "))
                global DURATION
                old_duration = DURATION
                DURATION = duration
                audio = test_recording()
                if audio is not None:
                    test_playback(audio)
                DURATION = old_duration
            except ValueError:
                print("❌ Invalid duration. Please enter a number.")
        elif choice == "4":
            run_full_test()
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    import sys
    
    print("\n🎙️  Voice Agent Audio Test")
    print("Day 1 - Exercise 1\n")
    
    # Check if running in interactive mode
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        run_full_test()
        print("\n💡 Tip: Run with --interactive flag for more options:")
        print("   python 01_audio_test.py --interactive")

# Made with Bob

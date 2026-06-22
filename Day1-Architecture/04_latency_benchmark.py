"""
Day 1 - Exercise 4: Latency Benchmark

This script measures and analyzes latency in each component of the voice pipeline.
Understanding latency is crucial for building responsive voice agents.
"""

import time
import statistics
from datetime import datetime
import json
import os


class LatencyBenchmark:
    """Benchmark latency for voice agent components."""
    
    def __init__(self):
        self.results = {
            'audio_recording': [],
            'vad': [],
            'asr': [],
            'llm': [],
            'tts': [],
            'audio_playback': [],
            'total_pipeline': []
        }
        
    def benchmark_audio_recording(self, duration=5, iterations=3):
        """Benchmark audio recording latency."""
        print("\n📊 Benchmarking Audio Recording...")
        print(f"   Recording {duration}s audio, {iterations} iterations")
        
        try:
            import sounddevice as sd
            import numpy as np
            
            for i in range(iterations):
                start = time.time()
                
                # Record audio
                audio = sd.rec(
                    int(duration * 16000),
                    samplerate=16000,
                    channels=1,
                    dtype='int16'
                )
                sd.wait()
                
                elapsed = time.time() - start
                self.results['audio_recording'].append(elapsed)
                print(f"   Iteration {i+1}: {elapsed:.3f}s")
            
            return True
            
        except ImportError:
            print("   ⚠️  sounddevice not installed, using simulated values")
            self.results['audio_recording'] = [duration + 0.05] * iterations
            return False
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False
    
    def benchmark_vad(self, iterations=10):
        """Benchmark Voice Activity Detection latency."""
        print("\n📊 Benchmarking VAD...")
        print(f"   Processing audio segments, {iterations} iterations")
        
        try:
            import numpy as np
            
            # Simulate VAD processing on 1 second of audio
            audio_length = 16000  # 1 second at 16kHz
            
            for i in range(iterations):
                start = time.time()
                
                # Simulate VAD processing
                audio = np.random.randint(-32768, 32767, audio_length, dtype=np.int16)
                
                # Simple energy-based VAD simulation
                energy = np.sum(audio.astype(np.float32) ** 2) / len(audio)
                is_speech = energy > 1000000
                
                elapsed = time.time() - start
                self.results['vad'].append(elapsed)
            
            avg = statistics.mean(self.results['vad'])
            print(f"   Average: {avg*1000:.2f}ms")
            return True
            
        except ImportError:
            print("   ⚠️  numpy not installed, using simulated values")
            self.results['vad'] = [0.02] * iterations
            return False
    
    def benchmark_asr(self, iterations=5):
        """Benchmark ASR (Speech-to-Text) latency."""
        print("\n📊 Benchmarking ASR...")
        print(f"   Simulating Whisper transcription, {iterations} iterations")
        
        # Simulate different Whisper model speeds
        models = {
            'tiny': (0.15, 0.25),
            'base': (0.25, 0.40),
            'small': (0.40, 0.60),
            'medium': (0.80, 1.20),
            'large': (1.50, 2.50)
        }
        
        print("\n   Model Performance (5s audio):")
        for model_name, (min_time, max_time) in models.items():
            avg_time = (min_time + max_time) / 2
            print(f"   {model_name:8s}: {avg_time:.2f}s")
        
        # Use 'base' model for benchmark
        for i in range(iterations):
            # Simulate processing time
            latency = 0.3 + (i * 0.02)  # Slight variation
            time.sleep(latency)
            self.results['asr'].append(latency)
        
        avg = statistics.mean(self.results['asr'])
        print(f"\n   Average (base model): {avg:.3f}s")
        return True
    
    def benchmark_llm(self, iterations=5):
        """Benchmark LLM inference latency."""
        print("\n📊 Benchmarking LLM...")
        print(f"   Simulating response generation, {iterations} iterations")
        
        # Simulate different LLM speeds
        models = {
            'GPT-3.5-turbo (API)': (0.5, 1.0),
            'GPT-4 (API)': (1.0, 2.5),
            'Claude-3-Haiku (API)': (0.4, 0.8),
            'Claude-3-Sonnet (API)': (0.8, 1.5),
            'Llama-2-7B (Local)': (1.5, 3.0),
            'Mistral-7B (Local)': (1.2, 2.5)
        }
        
        print("\n   Model Performance (50 tokens):")
        for model_name, (min_time, max_time) in models.items():
            avg_time = (min_time + max_time) / 2
            print(f"   {model_name:25s}: {avg_time:.2f}s")
        
        # Use GPT-3.5 for benchmark
        for i in range(iterations):
            latency = 0.7 + (i * 0.05)
            time.sleep(latency)
            self.results['llm'].append(latency)
        
        avg = statistics.mean(self.results['llm'])
        print(f"\n   Average (GPT-3.5): {avg:.3f}s")
        return True
    
    def benchmark_tts(self, iterations=5):
        """Benchmark TTS (Text-to-Speech) latency."""
        print("\n📊 Benchmarking TTS...")
        print(f"   Simulating speech synthesis, {iterations} iterations")
        
        # Simulate different TTS speeds
        models = {
            'Piper (Local)': (0.2, 0.4),
            'Coqui TTS (Local)': (0.5, 0.8),
            'ElevenLabs (API)': (0.3, 0.7),
            'Google Cloud TTS (API)': (0.2, 0.5),
            'Azure Neural TTS (API)': (0.3, 0.6)
        }
        
        print("\n   Model Performance (20 words):")
        for model_name, (min_time, max_time) in models.items():
            avg_time = (min_time + max_time) / 2
            print(f"   {model_name:25s}: {avg_time:.2f}s")
        
        # Use Piper for benchmark
        for i in range(iterations):
            latency = 0.3 + (i * 0.02)
            time.sleep(latency)
            self.results['tts'].append(latency)
        
        avg = statistics.mean(self.results['tts'])
        print(f"\n   Average (Piper): {avg:.3f}s")
        return True
    
    def benchmark_audio_playback(self, iterations=3):
        """Benchmark audio playback latency."""
        print("\n📊 Benchmarking Audio Playback...")
        print(f"   Playing 3s audio, {iterations} iterations")
        
        try:
            import sounddevice as sd
            import numpy as np
            
            # Generate 3 seconds of audio
            duration = 3
            sample_rate = 16000
            t = np.linspace(0, duration, int(sample_rate * duration))
            audio = np.sin(2 * np.pi * 440 * t) * 0.3
            audio = (audio * 32767).astype(np.int16)
            
            for i in range(iterations):
                start = time.time()
                sd.play(audio, sample_rate)
                sd.wait()
                elapsed = time.time() - start
                self.results['audio_playback'].append(elapsed)
                print(f"   Iteration {i+1}: {elapsed:.3f}s")
            
            return True
            
        except ImportError:
            print("   ⚠️  sounddevice not installed, using simulated values")
            self.results['audio_playback'] = [3.05] * iterations
            return False
    
    def calculate_total_pipeline(self):
        """Calculate total pipeline latency."""
        print("\n📊 Calculating Total Pipeline Latency...")
        
        # Get average for each component
        components = {
            'Audio Recording': self.results['audio_recording'],
            'VAD': self.results['vad'],
            'ASR': self.results['asr'],
            'LLM': self.results['llm'],
            'TTS': self.results['tts'],
            'Audio Playback': self.results['audio_playback']
        }
        
        print("\n   Component Averages:")
        total = 0
        for name, values in components.items():
            if values:
                avg = statistics.mean(values)
                total += avg
                print(f"   {name:20s}: {avg:.3f}s")
        
        self.results['total_pipeline'] = [total]
        
        print(f"\n   {'='*40}")
        print(f"   {'TOTAL LATENCY':20s}: {total:.3f}s")
        print(f"   {'='*40}")
        
        # Provide recommendations
        print("\n   💡 Recommendations:")
        if total > 3.0:
            print("   ⚠️  High latency detected (>3s)")
            print("   • Consider using faster models")
            print("   • Implement streaming where possible")
            print("   • Use local models to reduce network latency")
        elif total > 1.5:
            print("   ⚠️  Moderate latency (1.5-3s)")
            print("   • Good for most use cases")
            print("   • Consider streaming for better UX")
        else:
            print("   ✅ Excellent latency (<1.5s)")
            print("   • Great for real-time conversations")
    
    def generate_report(self):
        """Generate a detailed benchmark report."""
        print("\n" + "="*60)
        print("LATENCY BENCHMARK REPORT")
        print("="*60)
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\nGenerated: {timestamp}")
        
        print("\n📊 Detailed Statistics:")
        print("-" * 60)
        
        for component, values in self.results.items():
            if values and component != 'total_pipeline':
                avg = statistics.mean(values)
                if len(values) > 1:
                    std = statistics.stdev(values)
                    min_val = min(values)
                    max_val = max(values)
                    
                    print(f"\n{component.replace('_', ' ').title()}:")
                    print(f"  Average: {avg:.3f}s")
                    print(f"  Std Dev: {std:.3f}s")
                    print(f"  Min:     {min_val:.3f}s")
                    print(f"  Max:     {max_val:.3f}s")
                else:
                    print(f"\n{component.replace('_', ' ').title()}:")
                    print(f"  Average: {avg:.3f}s")
        
        print("\n" + "="*60)
    
    def save_results(self, filename="benchmark_results.json"):
        """Save benchmark results to a JSON file."""
        os.makedirs("benchmarks", exist_ok=True)
        filepath = os.path.join("benchmarks", filename)
        
        data = {
            'timestamp': datetime.now().isoformat(),
            'results': self.results,
            'summary': {
                component: {
                    'average': statistics.mean(values) if values else 0,
                    'count': len(values)
                }
                for component, values in self.results.items()
            }
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"\n💾 Results saved to: {filepath}")
    
    def run_full_benchmark(self):
        """Run complete benchmark suite."""
        print("\n" + "="*60)
        print("VOICE AGENT LATENCY BENCHMARK")
        print("="*60)
        print("\nThis benchmark measures latency for each component")
        print("of the voice agent pipeline.")
        print("="*60)
        
        input("\nPress Enter to start benchmark...")
        
        # Run all benchmarks
        self.benchmark_audio_recording(duration=5, iterations=3)
        self.benchmark_vad(iterations=10)
        self.benchmark_asr(iterations=5)
        self.benchmark_llm(iterations=5)
        self.benchmark_tts(iterations=5)
        self.benchmark_audio_playback(iterations=3)
        
        # Calculate totals
        self.calculate_total_pipeline()
        
        # Generate report
        self.generate_report()
        
        # Save results
        self.save_results()
        
        print("\n✅ Benchmark complete!")


def main():
    """Main function to run the benchmark."""
    benchmark = LatencyBenchmark()
    
    try:
        benchmark.run_full_benchmark()
    except KeyboardInterrupt:
        print("\n\n⚠️  Benchmark interrupted by user.")
        print("Partial results:")
        benchmark.generate_report()


if __name__ == "__main__":
    main()

# Made with Bob

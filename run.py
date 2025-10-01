import multiprocessing
import subprocess
import time
import sys

# To run Jarvis
def startJarvis():
    try:
        from main import start
        start()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

# To run hotword with restart capability
def listenHotword():
    max_restarts = 3
    restart_count = 0
    
    while restart_count < max_restarts:
        try:
            from engine.features import hotword
            hotword()
            break
        except Exception as e:
            restart_count += 1
            if restart_count < max_restarts:
                time.sleep(2)
            else:
                break

# Start both processes
if __name__ == '__main__':
    try:
        print("Starting JARVIS...")
        
        p1 = multiprocessing.Process(target=startJarvis, name="JarvisMain")
        p2 = multiprocessing.Process(target=listenHotword, name="HotwordDetection")
        
        p1.start()
        p2.start()
        
        p1.join()
        
        if p2.is_alive():
            p2.terminate()
            p2.join(timeout=3)
            if p2.is_alive():
                p2.kill()
                p2.join()
        
        print("JARVIS stopped")
        
    except KeyboardInterrupt:
        print("\nStopping...")
        
        if 'p1' in locals() and p1.is_alive():
            p1.terminate()
            p1.join(timeout=3)
            
        if 'p2' in locals() and p2.is_alive():
            p2.terminate()
            p2.join(timeout=3)
        
    except Exception as e:
        print(f"System error: {e}")
        
        # Emergency cleanup
        if 'p1' in locals() and p1.is_alive():
            p1.kill()
            
        if 'p2' in locals() and p2.is_alive():
            p2.kill()
            
        sys.exit(1)
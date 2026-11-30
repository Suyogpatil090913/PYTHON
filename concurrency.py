@@ -0,0 +1,7 @@import threadingdef task():     print("Thread running")thread = threading.Thread(target=task) print(f'thread created:{thread.name}') 

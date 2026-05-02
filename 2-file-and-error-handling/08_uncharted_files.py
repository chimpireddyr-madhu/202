# 1. Create the file and write the original secret message
sent_message = 'Hey there! This is a secret message.'

with open('sent_message.txt', 'w') as file:
    file.write(sent_message)

# 2. The "Unsend" Process: Read, seek, overwrite, and truncate
with open('sent_message.txt', 'r+') as file:
    # Read the sent message from the file
    original_message = file.read()
    
    # Move the cursor back to the beginning (0) so we can overwrite
    file.seek(0)
    
    # Modify the message to simulate unsending
    unsent_message = 'This message has been unsent.'
    file.write(unsent_message)
    
    # Use .truncate() to chop off any leftover characters from the old message
    file.truncate(len(unsent_message)) 
    
    # 3. The Verification: Move the cursor back to the beginning ONE MORE TIME
    file.seek(0)
    
    # Read exactly what is currently inside the file
    final_file_content = file.read()

# 4. Print the results!
print("What the file used to say:", original_message)
print("What the file says now:", final_file_content)

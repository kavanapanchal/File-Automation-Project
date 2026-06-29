import os
import logging

# 1. Set up the logging file to track our actions
logging.basicConfig(
    filename='log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. Ask the user for the folder path
folder_path = input("Enter the folder path to clean up: ").strip()

# Clean up quotes if the user dragged and dropped the folder into the terminal
if folder_path.startswith('"') and folder_path.endswith('"'):
    folder_path = folder_path[1:-1]

# Check right away if the folder path actually exists
if not os.path.exists(folder_path):
    print("[Error] That folder path does not exist. Please check it and try again.")
    exit()

# 3. Start our main program menu loop
while True:
    print("\n========================================")
    print("        MY FILE AUTOMATION SCRIPT       ")
    print("========================================")
    print("1. Rename files sequentially")
    print("2. Sort files into folders by type")
    print("3. Delete temporary files (.tmp)")
    print("4. Exit program")
    print("========================================")
    
    user_choice = input("What do you want to do? (1-4): ").strip()
    
    if user_choice == "4":
        print("\nExiting the program. Have a great day!")
        break
        
    if user_choice not in ["1", "2", "3"]:
        print("\n[Invalid Option] Please type 1, 2, 3, or 4.")
        continue

    # Read the folder items freshly inside the loop
    try:
        all_items = os.listdir(folder_path)
        
        # Filter down to only files, ignoring folders, our script, and the log file
        files_to_process = []
        for item in all_items:
            full_item_path = os.path.join(folder_path, item)
            if os.path.isfile(full_item_path) and not item.endswith('.py') and item != 'log.txt':
                files_to_process.append(item)
                
    except Exception as error:
        print(f"\n[Error] Could not read the folder files: {error}")
        continue

    # --- EXECUTE ACTIONS ---
    try:
        # CHOICE 1: RENAME FILES
        if user_choice == "1":
            if not files_to_process:
                print("\n[Notice] No files found inside this folder to rename.")
                continue

            rename_count = 0
            for current_file in files_to_process:
                old_file_path = os.path.join(folder_path, current_file)
                file_extension = os.path.splitext(current_file)[1]
                
                while True:
                    new_file_name = f"file_{rename_count}{file_extension}"
                    new_file_path = os.path.join(folder_path, new_file_name)
                    if not os.path.exists(new_file_path):
                        break
                    rename_count += 1
                
                os.rename(old_file_path, new_file_path)
                logging.info(f"Renamed file: {current_file} -> {new_file_name}")
                rename_count += 1
                
            print(f"\n[Success] Files Renamed Successfully!")

        # CHOICE 2: SORT FILES BY EXTENSION
        elif user_choice == "2":
            if not files_to_process:
                print("\n[Notice] No files found inside this folder to sort.")
                continue

            sort_count = 0
            for current_file in files_to_process:
                old_file_path = os.path.join(folder_path, current_file)
                
                if '.' in current_file:
                    folder_name = current_file.split('.')[-1].lower()
                else:
                    folder_name = "no_extension"
                    
                target_subfolder = os.path.join(folder_path, folder_name)
                
                if not os.path.exists(target_subfolder):
                    os.makedirs(target_subfolder)
                    
                new_file_path = os.path.join(target_subfolder, current_file)
                
                if os.path.exists(new_path := new_file_path):
                    continue
                    
                os.rename(old_file_path, new_file_path)
                logging.info(f"Moved file: {current_file} into {folder_name}/ folder")
                sort_count += 1
                
            print(f"\n[Success] Files Sorted Successfully!")

        # CHOICE 3: DELETE TMP FILES (Fixed to scan explicitly for .tmp extensions)
        elif user_choice == "3":
            delete_count = 0
            
            # Look at all files in the directory to find any .tmp files left over
            for current_file in files_to_process:
                if current_file.lower().endswith('.tmp'):
                    os.remove(os.path.join(folder_path, current_file))
                    logging.info(f"Deleted temp file: {current_file}")
                    delete_count += 1
            
            if delete_count > 0:
                print(f"\n[Success] Temp Files Deleted Successfully!")
            else:
                print("\n[Notice] No temporary (.tmp) files were found to delete.")

    except Exception as run_error:
        logging.error(f"Error during step {user_choice}: {str(run_error)}")
        print(f"\n[Runtime Error] Something went wrong: {run_error}")
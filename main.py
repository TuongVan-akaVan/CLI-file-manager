import os
from setup_shell import SetUpShell
import commands

class CLIEntry(SetUpShell):
    prompt = 'file-tool> '
    intro = 'Welcome to the BASIC file manager.'

    ##  HELPER FUNCTIONS
    def validate_num_arg(self, args, min_argument, max_argument, is_dir):
        args = args.split()
        if len(args) == 0: raise ValueError(f"ERROR: No argument provided. This function requires at least {min_argument} argument(s)")
        if len(args) < min_argument: raise ValueError(f"ERROR: number of arguments is not enough. This function expect at least {min_argument} argument(s)")
        if len(args) > max_argument: raise ValueError(f"ERROR: Too many arguments, this functions only allows at max {max_argument} arguments")
        if is_dir and (not os.path.isdir(args[0])): raise ValueError(f"Fail: the given path is not a directory")
        args[0] = os.path.abspath(args[0])
        return args
    
    #   1. Cleaning the name 
    def do_clean_name(self, args):
        """
        SYNTAX: clean-name (path)
        Remove all special characters in a file name and convert the file name into 
        camelCase format. Accept the path of single file or a directory. If the path
        is a directory, clean name of all files non-recursively.
        """
        try:
            args = self.validate_num_arg(args, 1, 1, False)
            commands.clean_filename(args[0])
            print(f"Successfully clean name of all files")
        except ValueError as err: print(err)        

    #   2. bulk rename
    def do_mass_rename(self, args):
        """
        SYNTAX: mass-rename (dir-path) [project-name='noProject'] [datatype='raw']
        rename all files in given directory using the format: 
            <project> - <name> - <datatype> - renamed
        only accept path of directory
        """
        try:
            args = self.validate_num_arg(args, 1, 3, True)
            if len(args) == 3: 
                dir_path, project_name, datatype = args
                commands.bulk_rename(dir_path, project_name, datatype)
            elif len(args) == 2: commands.bulk_rename(args[0], args[1])
            else: commands.bulk_rename(args[0])
            print(f"Successfully mass rename !")
        except ValueError as err: print(err)
    
    #   3. organize files
    def do_categorize_file(self, args):
        """
        SYNTAX: categorize-file (path) (method) (seach-value)
        group all files which have the same search-value in name together in 1 folder
        the given directory must be mass renamed
        """
        # use try-catch to force user input enough 3 arguments
        try: 
            args = self.validate_num_arg(args, 3, 3, True)
            dir_path, method, search_value = args
            commands.organize_files(dir_path, method, search_value)
            print(f"Successfully categorize files based on provided arguments")
        except Exception as err: print(err) 
        
    #   4. merge files
    def do_merge(self, args):
        """
        SYNTAX: merge (path) [output-format='csv'] [strict-mode=False]
        - merge all files together and create the output file in the same directory
        - output file can be: csv, json, txt, and xlsx
        - strictMode raises Error if exist file that doesn't have the same base column in the directory
        """
        try:
            args = self.validate_num_arg(args, 1)
            if len(args) == 1: 
                res = commands.merge_file(args[0])
            elif len(args) == 2:
                res = commands.merge_file(args[0], args[1])
            elif len(args) == 3: 
                res = commands.merge_file(args[0], args[1], args[2])
            else: return print(f"ERROR: too much arguments given, give 3 max only")
            if res: print(f"successfully merge file")
            else: print(f"the given path is not a directory")
        except ValueError as err: print(err)
        
    #   5. convert file type
    def do_convert(self, args):
        """
        SYNTAX: convert (path) (output-format)
        convert data file into desired format. 
        Save in the current directory with the same name, but different extension
        """
        try: 
            args = self.validate_num_arg(args, 2, 2, True)
            commands.convert_file(args[0], args[1])
        except ValueError as err: return print(err)

    #   6. remove empty directory and file
    def do_remove_empty(self, args):
        """
        SYNTAX: remove-empty (file/directory) (path)
        remove empty files or empty directories within a directory
        """
        try:
            args = self.validate_num_arg(args, 2, 2, True)
            select_mode, dir_path = args
            if select_mode == 'directory':
                target_list = commands.get_empty_dir(dir_path)
                # get user confirmation
                print("This is empty directories: ")
                for dir in target_list: print(dir)
                user_confirm = input(f"Do you want to remove all of then? [y/n]: ").strip()
                if user_confirm == 'y' or user_confirm == 'yes': res = commands.remove_empty_folder(target_list)
                print(f"{res} empty directories removed !")
            elif select_mode == 'file':
                target_list = commands.get_empty_files(dir_path)
                # get user confirmation
                print("This is empty files: ")
                for file in target_list: print(file)
                user_confirm = input(f"Do you want to remove all of then? [y/n]: ").strip()
                if user_confirm == 'y' or user_confirm == 'yes': res = commands.remove_empty_file(target_list)
                print(f"{res} empty files removed !")
        except ValueError as err: return print(err)
        
        
    #   7. remove duplicated files
    def do_remove_duplicate(self, args):
        """
        SYNTAX: remove-duplicate (dir-path)
        remove content-duplicate files within a directory, regardless of file name
        """
        try:
            args = self.validate_num_arg(args, 1, 1, True)
            commands.remove_duplicated_files(args[0])
        except ValueError as err: print(err)

if __name__ == '__main__':
    CLIEntry().cmdloop()
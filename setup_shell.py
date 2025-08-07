from cmd import Cmd

class SetUpShell(Cmd):
    # helper functions
    def do_exit(self, args): 
        """
            Exit the program
        """
        print("SUCCESSFULLY EXIT")
        return True
    
    def do_help(self, args):
        """
            get instructions for command
        """
        if not args: return super().do_help(args)
        cmd_name = args.strip()
        func = getattr(self, 'do_'+cmd_name, None)
        if func == None: print('The command does not exist')
        else: print(func.__doc__)

    def preloop(self):
        self.do_help("")

    def emptyline(self):
        pass

    def default(self, arg):
       print(f"ERROR: Unknown Command !")
    
    def parseline(self, line):
        line = line.replace('-', '_')
        return super().parseline(line)


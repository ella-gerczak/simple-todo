import sys;
import pickle; 

todo_list = []; 
argv = sys.argv;
try: 	
	with open("cache.pkl", "ab+") as f:
		f.seek(0);
		todo_list = pickle.load(f);
		idstart = todo_list[len(todo_list)-1]["idnum"] + 1
except:
	todo_list = []
	idstart = 0

# Try to break open this python module later (the pickle module is insecure) once we focus more on security
if(len(sys.argv) > 2):
	action = argv[1];
	if(action == 'add'):
		todo_list.append(dict(status="new", idnum=idstart, name= argv[2]))
		print('\nA new task has been added to your todolist.\n');

	if(action == 'complete'):
		complete_id = argv[2];
		for task in todo_list:
			if(str(task["idnum"]) == complete_id):
				if(task["status"] != 'complete'):
					task["status"] = 'complete'
					print('\nCongratulations! Task complete!\n')
				else:
					print('\nThe task you selected is already complete.\n');
				break;

	if(action == 'remove'):
		remove_id = argv[2];
		todo_list = [d for d in todo_list if str(d.get("idnum")) != argv[2]]

	with open("cache.pkl", "wb") as f:
		pickle.dump(todo_list, f); 
elif(len(sys.argv) > 1):
	action = argv[1];
	if(action == 'list'):
		print('TODO')
		print(f"{'Id':<5} {'Status':<12} {'Name':<10}")
		print("-=" * 20)
		for task in todo_list:
			print(f"{task["idnum"]:<5} {task["status"]:<12} {task["name"]:<10}")

else:
	print('More arguments needed. [Add taskname], [Remove taskid], [Complete taskid] [list]')

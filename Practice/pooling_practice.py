import torch

# ----- Task 1 ----- #
tensor = torch.arange(20).reshape(5, 4).float()
average = tensor.mean(dim=0)
print ("Tensor:", tensor)
print ("Tensor shape:", tensor.shape)
print ("average (0):", average)
print ("average (1):", tensor.mean(dim=1))
print ("average shape:", average.shape)


# ----- Task 2 ----- #
t_0 = torch.zeros(1, 7, 4)
print ("T_0", t_0)
print ("T_0 shape", t_0.shape)
pool = t_0.mean(dim=1)
print ("Pool:", pool.shape)

# ----- Task 3 ----- #
task_3 = torch.arange(28).reshape(1, 7, 4).float()
print ("Task 3 shape:", task_3.shape)
task_3 = task_3[:, 1:-1, :]
print ("Task 3 Sliced Shape:", task_3)
average_task_3 = task_3.mean(dim=1)


# ----- Task 4 ----- #
string = "ABCDEFGHIJKLMNOPQRSTUVWXY"
chunks = []
for i in range(0, len(string), 10):
    chunk = string[i:i+10]
    chunks.append(chunk)
print ("List:", chunks)

    
# ----- Task 5 ----- #
t_1 = torch.tensor([1.0, 2.0, 3.0, 4.0])
t_2 = torch.tensor([5.0, 6.0, 7.0, 8.0])
t_3 = torch.tensor([9.0, 10.0, 11.0, 12.0])
t_stack = torch.stack([t_1, t_2, t_3])
print ("T_stack shape:", t_stack.shape)
print ("T_stack mean:", t_stack.mean(dim=0))
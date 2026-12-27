# nums = [1, 4, 6, 8, 9]

# if nums[2] < nums[3]:
#     print(nums[3])
# else:
#     print("List is not Empty")


def count_substring(string, sub_string):
 count = 0
 sub_len = len(sub_string)

 for i in range(len(string) - sub_len + 1):
     if string[i : i + sub_len] == sub_string:
        count += 1
        return count

     
string = input().strip()
sub_string = input().strip()
    
count = count_substring(string, sub_string)
print(count)

# print(count)
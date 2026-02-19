const number =[12,34,56,2,90]

let max_num = number[0]

for (num of number){
    if (num > max_num){
        max_num = num
    }
}

console.log(max_num)
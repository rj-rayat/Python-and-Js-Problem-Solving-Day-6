const number = [1,2,2,3,4,4,5]

const originalList = []
for (let num of number){
    if (!originalList.includes(num)){
        originalList.push(num)
    }
}

console.log(originalList)
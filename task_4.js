number = [23, 44, 32, 67, 2]

evenNumber = []
for (let num of number){
    if ( num % 2 == 0){
        evenNumber.push(num)
    }
}

console.log(evenNumber)
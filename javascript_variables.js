
let person= {
     firstName :"yusuf",
    lastName:"justice",
    age :40,
    salary :30000,
     userName: "morgakj",
     isMarried: false

};
Object.assign(person,{city:"lagos",nationality:"Nigeria"});
delete person.isMarried
if("firstName" in person) {
    console.log( 'congratulations your name is in our record' ,"");
}
else{
    console.log('sorry you misss it out');
}



//console.log(person,typeof(person));
//console.log(Object.values(person))
//console.log(Object.keys(person))
//console.log(Object.entries(person))
console.log('isMarried ' in person)
console.log('age'in person)

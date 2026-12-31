read("reverse-scale.gp");
AA=648*a+41796;BB=-198288*a-1829952;
if(AA!=A*a^4||BB!=B*a^6,error("Fisher scale"));
print(["exact Fisher reference verified",AA,BB,u]);

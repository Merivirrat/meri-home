{
read("bianchi-from-hecke-mod25/source-signed.gp");
e1N=Nr;e1rows=rowsrc;if(e1N!=145543303171453 || #e1rows!=412,error("target input"));
read("bianchi-mod5-paley-conic/d3-source.gp");
if(Nr!=73 || e1rows!=rowsrc,error("historical source signed traces differ"));
print("PASS E1 target signed traces coincide with all 412 historical E0 rows (posthoc only); distinct conductors ",e1N," and ",Nr);
}

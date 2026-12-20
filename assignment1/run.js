const fs = require("fs")
const read = name => EJSON.parse(fs.readFileSync(name+".json","utf8"),{relaxed:true})
const gym = db.getSiblingDB("gym_assignment1_075021_demo")
const data = read("clean")
const queries = read("queries")
const expected = read("results")
if (Object.keys(data).some(c=>gym.getCollectionNames().includes(c))) {
  throw Error("Use a fresh database name to protect existing collections.")
}
for (const [name,rows] of Object.entries(data)) {
  gym.createCollection(name)
  gym.getCollection(name).insertMany(rows)
}
const normalize = x => Array.isArray(x) ? x.map(normalize) :
  x && typeof x === "object" ? Object.fromEntries(Object.keys(x).sort().map(k=>[k,normalize(x[k])])) : x
const canonical = x => JSON.stringify(normalize(JSON.parse(EJSON.stringify(x,{relaxed:true}))))
for (const [name,command] of Object.entries(queries)) {
  const response = gym.runCommand(command)
  if (!response.ok) throw Error(response.errmsg)
  const result = response.cursor ? response.cursor.firstBatch : response.n
  print(name, EJSON.stringify(result))
  if (canonical(result)!==canonical(expected[name])) throw Error("Mismatch in "+name)
}
print("All 11 results match.")

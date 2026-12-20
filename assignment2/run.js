const fs = require('fs')
const read = name => JSON.parse(fs.readFileSync(name+'.json','utf8'))
const target = db.getSiblingDB('bdma_a2_075021_demo')
const data = read('clean')
if(Object.keys(data).some(c=>target.getCollectionNames().includes(c))) throw Error('Choose an unused demo database')
for(const [c,rows] of Object.entries(data)) target.getCollection(c).insertMany(rows)
for(const [c,q] of Object.entries(read('queries'))){
 const result=target.getCollection(c).aggregate(q.pipeline).toArray()
 printjson(result)
}

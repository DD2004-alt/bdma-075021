const fs = require('fs')
const read = file => JSON.parse(fs.readFileSync(file+'.json','utf8'))
const source = db.getSiblingDB('bdma_a2_075021')
const expected = read('results')
for (const [name,q] of Object.entries(read('queries'))){
  const rows=source.getCollection(name).aggregate(q.pipeline).toArray()
  if(rows.length!==expected[name].length) throw Error(name+' group count mismatch')
  rows.forEach((x,i)=>{
    const y=expected[name][i]
    if (x._id.work!==y._id.work || x._id.hour!==y._id.hour ||
        x.observations!==y.observations || x.rentals!==y.rentals ||
        Math.abs(x.mean-y.mean)>1e-8) throw Error(name+' mismatch at '+i)
  })
  print(name+' verified groups: '+rows.length)
}

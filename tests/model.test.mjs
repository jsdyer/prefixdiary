import test from "node:test";
import assert from "node:assert/strict";
import {selectRows,changedFields} from "../web/model.mjs";
const d=[["902-200",["In Service","N","Halifax","NS","Example","1","",""]],["604-200",["Available","N","","","","","",""]]];
test("prefix, town, area and bookmarks combine",()=>{
 assert.equal(selectRows(d,"902","","hali",null).length,1);
 assert.equal(selectRows(d,"","","902200",null)[0][0],"902-200");
 assert.equal(selectRows(d,"604","","",new Set(["902-200"])).length,0);
});
test("assignment edits identify the changed field",()=>assert.match(changedFields(d[0][1],d[1][1]),/Status In Service → Available/));

import {phoneParts} from '../web/model.mjs';
test('ported-number lookup keeps only publicly assigned prefix and thousands block', () => {
  assert.deepEqual(phoneParts('+1 (942) 945-4123'), {prefix:'942-945',block:'942-945-4'});
  assert.deepEqual(phoneParts('902-200'), {prefix:'902-200',block:null});
  assert.equal(phoneParts('Halifax'),null);
});

import {searchScope} from '../web/model.mjs';
test('city matches stay distinct from similarly named exchanges, carriers and remarks',()=>{
 const foreign=["418-428",["In Service","N","St-Ferdinand-D'Halifax","QC","","","",""]];
 const carrier=["902-201",["In Service","N","Dartmouth","NS","Halifax Example","","","902-200"]];
 const town=["514-210",["In Service","N","Montreal","QC","","","",""]];
 const rows=[foreign,carrier,d[0],town];
 for(const term of ["Halifax","Halifax, NS"]) assert.deepEqual(selectRows(rows,"","",term,null),[d[0]]);
 assert.deepEqual(selectRows(rows,"418","","Halifax",null),[]);
 assert.deepEqual(selectRows(rows,"","","Halifax",null,{term:'halifax',exact:false}),rows.slice(0,3));
 assert.deepEqual(selectRows(rows,"","","Montréal",null),[town]);
 assert.deepEqual(selectRows(rows,"","","902-200",null),[d[0]]);
 // Applying the same scope to a removed row must not broaden the historical match.
 assert.deepEqual(selectRows([foreign],"","","Halifax",null,searchScope(rows,'Halifax')),[]);
});

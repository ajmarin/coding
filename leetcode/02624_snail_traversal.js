/**
 * @param {number} rowsCount
 * @param {number} colsCount
 * @return {Array<Array<number>>}
 */
Array.prototype.snail = function (rowsCount, colsCount) {
  if (this.length != rowsCount * colsCount) return [];
  const ans = new Array(rowsCount).fill(0).map(() => []);

  for (let c = 0, idx = 0; c < colsCount; ++c)
    if (c & 1)
      for (let r = rowsCount - 1; r != -1; --r) ans[r].push(this[idx++]);
    else for (let r = 0; r < rowsCount; ++r) ans[r].push(this[idx++]);
  return ans;
};

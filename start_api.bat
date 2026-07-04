// 光脉智联前端对接示例：把机器学习 API 输出接入 AI模型中心页面
// 用法：在前端页面中引入本文件，并把后端 API 地址设置为 window.GUANGMAI_ML_API
window.GUANGMAI_ML_API = window.GUANGMAI_ML_API || "http://127.0.0.1:8000";

async function fetchModelStatus() {
  const res = await fetch(`${window.GUANGMAI_ML_API}/model/status`);
  return await res.json();
}

async function predictWindowFeature(featurePayload) {
  const res = await fetch(`${window.GUANGMAI_ML_API}/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(featurePayload)
  });
  return await res.json();
}

async function edgeInfer(featurePayload) {
  const res = await fetch(`${window.GUANGMAI_ML_API}/edge/infer`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(featurePayload)
  });
  return await res.json();
}

window.GuangmaiMLAdapter = { fetchModelStatus, predictWindowFeature, edgeInfer };

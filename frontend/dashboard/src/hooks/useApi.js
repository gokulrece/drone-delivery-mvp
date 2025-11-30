import axios from "axios";
import { API } from "../api";

export const useApi = () => {
  const get = async (path) => (await axios.get(API + path)).data;
  const post = async (path, data) => (await axios.post(API + path, data)).data;
  return { get, post };
};

/** Stable TikTok Web fields. Other provider properties remain available as JSON. */
import type { Json } from "./errors";
type Data = Record<string, Json>;
export type User = Data & { userInfo: Data & { user: Data } };
export type Post = Data & { itemInfo: Data & { itemStruct: Data } };
export type Music = Data & { musicInfo: Data & { music: Data } };
export type Hashtag = Data & { challengeInfo: Data & { challenge: Data } };
export type Live = Data & { data: Data };
type Paging = Data & {
  cursor?: number | string;
  hasMore?: boolean;
  minCursor?: number | string;
  maxCursor?: number | string;
};
export type Users = Paging & { userList: Data[] };
export type Posts = Paging & { itemList: Data[] };
export type Playlists = Paging & { playList: Data[] };
export type Dramas = Paging & { dramaList: Data[] };
export type Comments = Paging & { comments: Data[] };
export type Search = Paging & {
  has_more?: boolean | number;
  search_id?: string;
  data?: Data[];
  user_list?: Data[];
  item_list?: Data[];
  music_list?: Data[];
  live_list?: Data[];
  itemList?: Data[];
  userList?: Data[];
};

export function segment(value: string): string {
  if (!value || value === "." || value === ".." || /[/\\]/.test(value))
    throw new TypeError("Supply a single nonempty identifier");
  return encodeURIComponent(value);
}
export function headers(options: {
  region?: string;
  docBased?: boolean;
}): Record<string, string> {
  if (options.region !== undefined) {
    if (!/^[a-zA-Z]{2}$/.test(options.region))
      throw new TypeError("Use a two-letter country code");
    return { "X-Region": options.region.toUpperCase() };
  }
  return options.docBased ? { "X-Doc-Based": "true" } : {};
}

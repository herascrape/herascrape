/** Stable TikTok Web fields. Other provider properties remain available as JSON. */
import type { Json } from "./errors";
import type * as records from "./records";
type Data = Record<string, Json>;
export type User = Data & {
  userInfo: Data & {
    user: records.Creator;
    stats?: records.CreatorStats;
    statsV2?: records.CreatorStatsV2;
  };
};
export type Post = Data & {
  itemInfo: Data & { itemStruct: records.TikTokPost };
};
export type Music = Data & { musicInfo: Data & { music: records.Music } };
export type Hashtag = Data & {
  challengeInfo: Data & {
    challenge: records.Challenge;
    stats?: records.ChallengeStats;
  };
};
export type Live = Data & { data: records.Room };
type Paging = Data & {
  cursor?: number | string;
  hasMore?: boolean;
  minCursor?: number | string;
  maxCursor?: number | string;
};
export type Users = Paging & { userList: records.CreatorEntry[] };
export type Posts = Paging & { itemList: records.TikTokPost[] };
export type Playlists = Paging & { playList: records.Playlist[] };
export type Dramas = Paging & { dramaList: records.Drama[] };
export type Comments = Paging & { comments: records.TikTokComment[] };
export type Search = Paging & {
  has_more?: boolean | number;
  search_id?: string;
  data?: records.SearchHit[];
  user_list?: records.CreatorEntry[];
  item_list?: records.TikTokPost[];
  music_list?: records.Music[];
  live_list?: records.Room[];
  itemList?: records.TikTokPost[];
  userList?: records.CreatorEntry[];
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
